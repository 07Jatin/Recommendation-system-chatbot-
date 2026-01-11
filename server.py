import os
import json
import random
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from utils import sanitize_dataset

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# --- Data Structures ---
class Item:
    def __init__(self, id, name, description, rating, **kwargs):
        self.id = id
        self.name = name
        self.description = description
        self.rating = rating
        self.genre = kwargs.get('genre', [])
        self.category = kwargs.get('category', [])
        self.artist = kwargs.get('artist', '')
        self.year = kwargs.get('year', 0)
        self.price = kwargs.get('price', 0.0)
        self.poster_url = kwargs.get('poster_url', '')
        self.image_url = kwargs.get('image_url', '')

class Dataset:
    def __init__(self):
        self.movies = []
        self.music = []
        self.products = []

    def load_data(self):
        # 1. Load Movies
        try:
            with open(os.path.join(os.path.dirname(__file__), 'data', 'clean_dataset.json'), 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.movies = []
                for item in data.get('movies', []):
                    if item.get('rating') is None:
                        # Deterministic pseudo-rating
                        pseudo_rating = 6.0 + (abs(hash(item.get('name', ''))) % 36) / 10.0
                        item['rating'] = round(pseudo_rating, 1)
                    self.movies.append(Item(**item))
                print(f"DEBUG: Loaded {len(self.movies)} movies")
        except Exception as e:
            print(f"ERROR: Failed to load movies: {e}")

        # 2. Load Music (CSV)
        try:
            music_path = os.path.join(os.path.dirname(__file__), 'data', 'music.csv')
            if os.path.exists(music_path):
                self.music = load_music_from_csv(music_path)
                print(f"DEBUG: Loaded {len(self.music)} music tracks")
        except Exception as e:
            print(f"ERROR loading music: {e}")

        # 3. Load Products (Static)
        self.products = get_expanded_products()
        print(f"DEBUG: Loaded {len(self.products)} products")

# --- Helper Functions (Ported from app.py) ---

def load_music_from_csv(csv_path, limit=50):
    try:
        import pandas as pd
        df = pd.read_csv(csv_path)
        if len(df) > limit:
            df = df.sample(n=limit, random_state=42)
        music_items = []
        for idx, row in df.iterrows():
            track_name = str(row.get('track_name', row.get('song', 'Unknown Track')))
            artists = str(row.get('artists', row.get('artist', 'Unknown Artist')))
            album = str(row.get('album_name', ''))
            genre_str = str(row.get('track_genre', ''))
            genres = [g.strip() for g in genre_str.split(',')] if genre_str and genre_str != 'nan' else []
            description = f"Track by {artists} from the album {album}" if album and album != 'nan' else f"Track by {artists}"
            
            item = Item(
                id=len(music_items) + 1,
                name=track_name,
                description=description,
                rating=round(7.0 + (hash(track_name) % 30) / 10, 1),
                artist=artists,
                genre=genres
            )
            music_items.append(item)
        return music_items
    except Exception as e:
        print(f"Error csv: {e}")
        return []

def get_expanded_products():
    # Helper to create Item dicts easily
    items = [
        Item(101, "iPhone 15 Pro", "Apple's latest flagship with titanium design", 9.4, category=["Electronics", "Smartphone"], price=999),
        Item(102, "Samsung Galaxy S24 Ultra", "Ultimate Android experience with S Pen", 9.3, category=["Electronics", "Smartphone"], price=1299),
        Item(1, "Sony WH-1000XM5", "Premium noise-cancelling wireless headphones", 9.0, category=["Audio", "Headphones"], price=399),
        Item(6, "Apple MacBook Pro M3", "Powerful laptop for professionals", 9.2, category=["Computers", "Laptop"], price=1999),
        Item(15, "PlayStation 5", "Next-gen gaming console", 9.1, category=["Gaming", "Console"], price=499),
        Item(13, "Kindle Paperwhite", "Waterproof e-reader", 8.8, category=["Reading", "E-Reader"], price=139),
        Item(25, "Instant Pot Duo", "Multi-functional pressure cooker", 8.7, category=["Kitchen", "Appliance"], price=89),
    ]
    # Add more if needed from original list
    return items

def calculate_similarity(item1, item2, category):
    return random.uniform(0.7, 0.95) # Simplified simulation

def detect_category(query, dataset):
    query_lower = query.lower()
    movie_keywords = ['movie', 'film', 'watch', 'cinema']
    music_keywords = ['song', 'music', 'artist', 'listen']
    product_keywords = ['buy', 'product', 'price', 'phone']
    
    if any(kw in query_lower for kw in movie_keywords): return 'movies'
    if any(kw in query_lower for kw in music_keywords): return 'music'
    if any(kw in query_lower for kw in product_keywords): return 'products'
    
    if dataset:
        for item in dataset.movies:
            if query_lower in item.name.lower(): return 'movies'
        for item in dataset.products:
            if query_lower in item.name.lower(): return 'products'
        for item in dataset.music:
            if query_lower in item.name.lower(): return 'music'
            
    return 'general'

def find_recommendations(query, category, dataset):
    items = getattr(dataset, category, None)
    if not items: return None
    
    query_lower = query.lower()
    
    # Generic category browsing
    if query_lower in [category, category[:-1], f"show me {category}", f"recommend {category}"]:
        sorted_items = sorted(items, key=lambda x: (x.rating or 0), reverse=True)
        top_items = sorted_items[:5]
        return {"matched": top_items[0], "recommendations": top_items[1:4]}

    matched_item = None
    for item in items:
        if query_lower in item.name.lower():
            matched_item = item
            break
        if hasattr(item, 'artist') and query_lower in item.artist.lower():
            matched_item = item
            break
            
    if not matched_item:
        for item in items:
            if query_lower in item.description.lower():
                matched_item = item
                break
                
    if matched_item:
        # Get random recommendations for simulation
        others = [i for i in items if i.id != matched_item.id]
        recs = random.sample(others, min(3, len(others)))
        return {"matched": matched_item, "recommendations": recs}
        
    return None

# --- Global Dataset ---
dataset = Dataset()
dataset.load_data()

# --- Routes ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    category = detect_category(user_message, dataset)
    
    if category == 'general':
        # Check if it was a failed search attempt or actual small talk
        is_search_intent = any(kw in user_message.lower() for kw in ['find', 'search', 'recommend'])
        if is_search_intent:
             return jsonify({
                "type": "text",
                "message": f"I couldn't find matches for '{user_message}'. Try searching for specific movies like 'Avatar' or browsing by typing 'movies'."
            })
        else:
            return jsonify({
                "type": "text",
                "message": "I'm a recommendation bot! Ask me about movies, music, or products."
            })

    result = find_recommendations(user_message, category, dataset)
    
    if result:
        matched = result['matched']
        recs = result['recommendations']
        
        return jsonify({
            "type": "recommendation",
            "message": f"Found **{matched.name}**! Here are some similar {category}:",
            "data": {
                "matched": {
                    "name": matched.name,
                    "rating": matched.rating,
                    "description": matched.description,
                    "artist": getattr(matched, 'artist', ''),
                    "category": matched.category
                },
                "recommendations": [
                    {
                        "name": r.name,
                        "rating": r.rating,
                        "description": r.description,
                        "artist": getattr(r, 'artist', ''),
                        "category": r.category
                    } for r in recs
                ]
            }
        })
    else:
        return jsonify({
            "type": "text",
            "message": f"No specific matches found for '{user_message}' in {category}."
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
