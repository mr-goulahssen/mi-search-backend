#!/usr/bin/env python3
"""
Article Generator Script for Mi-Search
Generates sample articles with multilingual content
"""

import json
import requests
from datetime import datetime, timedelta
import random

# Sample article templates for generation
ARTICLE_TEMPLATES = {
    "Technology": {
        "en": [
            {
                "title": "Web Development",
                "excerpt": "Web development is the work involved in developing websites for the Internet or an intranet.",
                "content": "Web development encompasses many different skills and disciplines in the production and design of web sites. Different web professionals may be involved in web design, web content creation, client-side scripting, and server configuration."
            },
            {
                "title": "Machine Learning",
                "excerpt": "Machine learning is a branch of artificial intelligence focused on the development of computer programs that can teach themselves.",
                "content": "Machine learning algorithms build a model based on sample data, known as training data, in order to make predictions without being explicitly programmed. Machine learning is closely related to computational statistics."
            },
        ],
        "ar": [
            {
                "title": "تطوير الويب",
                "excerpt": "تطوير الويب هو العمل المتعلق بتطوير المواقع على الإنترنت أو الإنترانت.",
                "content": "يشمل تطوير الويب العديد من المهارات المختلفة والتخصصات في إنتاج وتصميم مواقع الويب. قد يشارك متخصصون مختلفون في التصميم والمحتوى والبرمجة."
            },
            {
                "title": "التعلم الآلي",
                "excerpt": "التعلم الآلي هو فرع من فروع الذكاء الاصطناعي يركز على تطوير برامج حاسوبية يمكنها تعليم نفسها.",
                "content": "تبني خوارزميات التعلم الآلي نموذجاً يعتمد على البيانات النموذجية لإجراء تنبؤات دون أن يتم برمجتها بشكل صريح."
            },
        ],
        "fr": [
            {
                "title": "Développement Web",
                "excerpt": "Le développement web est le travail impliqué dans le développement de sites Web pour Internet.",
                "content": "Le développement web englobe de nombreuses compétences différentes et disciplines dans la production et la conception de sites Web."
            },
            {
                "title": "Apprentissage Automatique",
                "excerpt": "L'apprentissage automatique est une branche de l'IA axée sur le développement de programmes informatiques qui peuvent s'auto-apprendre.",
                "content": "Les algorithmes d'apprentissage automatique construisent un modèle basé sur les données d'entraînement pour faire des prédictions sans être explicitement programmés."
            },
        ]
    },
    "Science": {
        "en": [
            {
                "title": "Biology",
                "excerpt": "Biology is the scientific study of life. It is a natural science with a broad scope.",
                "content": "The word biology is derived from the Greek words 'bio' meaning life and 'logos' meaning study. Biology seeks to understand the structure and dynamics of living systems."
            },
        ],
        "ar": [
            {
                "title": "علم الأحياء",
                "excerpt": "علم الأحياء هو الدراسة العلمية للحياة. إنه علم طبيعي بنطاق واسع.",
                "content": "يسعى علم الأحياء إلى فهم بنية وديناميكيات الأنظمة الحية. يتناول دراسة توافقات الكائنات الحية مع بيئتها."
            },
        ],
        "fr": [
            {
                "title": "Biologie",
                "excerpt": "La biologie est l'étude scientifique de la vie. C'est une science naturelle d'une portée très large.",
                "content": "La biologie cherche à comprendre la structure et la dynamique des systèmes vivants. C'est une science qui embrasse de nombreuses disciplines."
            },
        ]
    },
    "History": {
        "en": [
            {
                "title": "Ancient Civilizations",
                "excerpt": "Ancient civilizations were societies that existed in past ages of mankind.",
                "content": "The study of ancient civilizations helps us understand how humans have evolved and organized themselves. Major ancient civilizations include Egypt, Mesopotamia, India, and China."
            },
        ],
        "ar": [
            {
                "title": "الحضارات القديمة",
                "excerpt": "الحضارات القديمة كانت مجتمعات موجودة في العصور الماضية من البشرية.",
                "content": "تساعدنا دراسة الحضارات القديمة على فهم كيف تطور البشر وكيفية تنظيم أنفسهم. كانت هناك حضارات عظيمة مثل مصر والعراق والهند والصين."
            },
        ],
        "fr": [
            {
                "title": "Civilisations Anciennes",
                "excerpt": "Les civilisations anciennes étaient des sociétés qui existaient à des âges passés de l'humanité.",
                "content": "L'étude des civilisations anciennes nous aide à comprendre comment les humains ont évolué et se sont organisés."
            },
        ]
    }
}

CATEGORIES = ["Technology", "Science", "History", "Geography", "Arts", "Sports"]

def generate_articles(count=3, api_url="http://localhost:5000/api/articles"):
    """Generate and post sample articles to the API"""
    
    categories = list(ARTICLE_TEMPLATES.keys())
    
    for i in range(count):
        category = random.choice(categories)
        lang = random.choice(["en", "ar", "fr"])
        
        # Get a random template
        templates = ARTICLE_TEMPLATES[category][lang]
        template = random.choice(templates)
        
        # Create article data
        article_data = {
            "title": {
                "en": template["title"] if lang == "en" else f"{template['title']} (Generated)",
                "ar": template["title"] if lang == "ar" else f"{template['title']} (مولد)",
                "fr": template["title"] if lang == "fr" else f"{template['title']} (Généré)"
            },
            "excerpt": {
                "en": template["excerpt"],
                "ar": template["excerpt"],
                "fr": template["excerpt"]
            },
            "content": {
                "en": template["content"],
                "ar": template["content"],
                "fr": template["content"]
            },
            "category": category,
            "author": "Article Generator"
        }
        
        try:
            response = requests.post(api_url, json=article_data)
            if response.status_code == 201:
                print(f"✅ Created article: {template['title']}")
            else:
                print(f"❌ Failed to create article: {response.status_code}")
        except Exception as e:
            print(f"❌ Error: {e}")

def fetch_articles(api_url="http://localhost:5000/api/articles"):
    """Fetch all articles from the API"""
    try:
        response = requests.get(api_url)
        if response.status_code == 200:
            articles = response.json()
            print(f"\n📚 Total Articles: {len(articles)}\n")
            for article in articles[:5]:  # Show first 5
                print(f"📖 {article['title'].get('en', 'N/A')} - {article['category']}")
            print(f"\n... and {len(articles) - 5} more" if len(articles) > 5 else "")
        else:
            print(f"Error fetching articles: {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the backend server is running: 'npm start' in the backend folder")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "generate":
            count = int(sys.argv[2]) if len(sys.argv) > 2 else 3
            print(f"🚀 Generating {count} sample articles...\n")
            generate_articles(count)
        elif command == "fetch":
            print("🔄 Fetching articles from API...\n")
            fetch_articles()
        else:
            print("Usage: python articles_generator.py [generate|fetch] [count]")
            print("  python articles_generator.py generate 5  # Generate 5 articles")
            print("  python articles_generator.py fetch       # Fetch all articles")
    else:
        print("Usage: python articles_generator.py [generate|fetch] [count]")
        print("  python articles_generator.py generate 5  # Generate 5 articles")
        print("  python articles_generator.py fetch       # Fetch all articles")
