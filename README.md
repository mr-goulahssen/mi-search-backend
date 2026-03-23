# Mi-Search Backend API

Clean, professional Node.js + Express backend for the Mi-Search encyclopedia platform.

## Setup

```bash
cd backend
npm install
npm start
```

Server runs on `http://localhost:5000`

## API Endpoints

### Articles

- `GET /api/articles` - Get all articles
- `GET /api/articles/:id` - Get article by ID
- `POST /api/articles` - Create new article
- `PUT /api/articles/:id` - Update article
- `DELETE /api/articles/:id` - Delete article

### Stats

- `GET /api/stats` - Get platform statistics
- `GET /api/health` - Health check

## Article Schema

```json
{
  "id": "uuid",
  "title": { "en": "...", "ar": "...", "fr": "..." },
  "excerpt": { "en": "...", "ar": "...", "fr": "..." },
  "content": { "en": "...", "ar": "...", "fr": "..." },
  "category": "Technology|Science|History|Geography|Arts|Sports",
  "author": "Author Name",
  "views": 0,
  "date": "2024-03-15",
  "createdAt": "2024-03-15T10:30:00Z"
}
```

## Generate Sample Articles

```bash
# Generate 5 new articles
python articles_generator.py generate 5

# Fetch all articles
python articles_generator.py fetch
```

**Requirements:** `pip install requests`

## Features

✅ RESTful API with CRUD operations
✅ JSON file storage (no database setup needed)
✅ CORS enabled for frontend integration
✅ UUID-based article IDs
✅ Multilingual support (EN, AR, FR)
✅ Category management
✅ View tracking
✅ Statistics endpoint
