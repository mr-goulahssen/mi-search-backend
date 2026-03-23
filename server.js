import express from 'express';
import cors from 'cors';
import fs from 'fs/promises';
import path from 'path';
import { fileURLToPath } from 'url';
import { v4 as uuidv4 } from 'uuid';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const articlesFilePath = path.join(__dirname, 'data', 'articles.json');

const app = express();
const PORT = 5000;

// Middleware
app.use(cors());
app.use(express.json());

// Helper: Ensure data directory exists
const ensureDataDir = async () => {
  const dataDir = path.join(__dirname, 'data');
  try {
    await fs.mkdir(dataDir, { recursive: true });
  } catch (error) {
    console.error('Error creating data directory:', error);
  }
};

// Helper: Read articles from JSON file
const readArticles = async () => {
  try {
    const data = await fs.readFile(articlesFilePath, 'utf8');
    return JSON.parse(data);
  } catch {
    return [];
  }
};

// Helper: Write articles to JSON file
const writeArticles = async (articles) => {
  await ensureDataDir();
  await fs.writeFile(articlesFilePath, JSON.stringify(articles, null, 2), 'utf8');
};

// ──── Routes ────

// GET all articles
app.get('/api/articles', async (req, res) => {
  try {
    const articles = await readArticles();
    res.json(articles);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch articles' });
  }
});

// GET article by ID
app.get('/api/articles/:id', async (req, res) => {
  try {
    const articles = await readArticles();
    const article = articles.find(a => a.id === req.params.id);
    if (!article) {
      return res.status(404).json({ error: 'Article not found' });
    }
    res.json(article);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch article' });
  }
});

// POST create new article
app.post('/api/articles', async (req, res) => {
  try {
    const { title, excerpt, content, category, author } = req.body;
    
    if (!title || !category) {
      return res.status(400).json({ error: 'Title and category are required' });
    }

    const articles = await readArticles();
    
    const newArticle = {
      id: uuidv4(),
      title: title || { en: '', ar: '', fr: '' },
      excerpt: excerpt || { en: '', ar: '', fr: '' },
      content: content || { en: '', ar: '', fr: '' },
      category,
      author: author || 'Anonymous',
      views: 0,
      date: new Date().toISOString().split('T')[0],
      createdAt: new Date().toISOString()
    };

    articles.push(newArticle);
    await writeArticles(articles);
    
    res.status(201).json(newArticle);
  } catch (error) {
    res.status(500).json({ error: 'Failed to create article' });
  }
});

// PUT update article
app.put('/api/articles/:id', async (req, res) => {
  try {
    const articles = await readArticles();
    const index = articles.findIndex(a => a.id === req.params.id);
    
    if (index === -1) {
      return res.status(404).json({ error: 'Article not found' });
    }

    const updatedArticle = { ...articles[index], ...req.body, id: req.params.id };
    articles[index] = updatedArticle;
    
    await writeArticles(articles);
    res.json(updatedArticle);
  } catch (error) {
    res.status(500).json({ error: 'Failed to update article' });
  }
});

// DELETE article
app.delete('/api/articles/:id', async (req, res) => {
  try {
    const articles = await readArticles();
    const index = articles.findIndex(a => a.id === req.params.id);
    
    if (index === -1) {
      return res.status(404).json({ error: 'Article not found' });
    }

    const deletedArticle = articles[index];
    articles.splice(index, 1);
    
    await writeArticles(articles);
    res.json({ message: 'Article deleted', article: deletedArticle });
  } catch (error) {
    res.status(500).json({ error: 'Failed to delete article' });
  }
});

// GET statistics
app.get('/api/stats', async (req, res) => {
  try {
    const articles = await readArticles();
    const categories = [...new Set(articles.map(a => a.category))];
    const totalViews = articles.reduce((sum, a) => sum + a.views, 0);
    
    res.json({
      totalArticles: articles.length,
      totalViews,
      totalCategories: categories.length,
      categories
    });
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch statistics' });
  }
});

// Health check
app.get('/api/health', (req, res) => {
  res.json({ status: 'Server is running' });
});

// Start server
app.listen(PORT, () => {
  console.log(`✅ Mi-Search API running on http://localhost:${PORT}`);
  console.log(`📚 GET  /api/articles`);
  console.log(`📝 POST /api/articles`);
  console.log(`✏️  PUT  /api/articles/:id`);
  console.log(`🗑️  DELETE /api/articles/:id`);
});
