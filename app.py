import streamlit as st
import sys
import os
# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Force reload 2
import pandas as pd
import json
import os
import csv
import io
from typing import List, Dict, Any, Optional
import time
from utils import sanitize_dataset



# Data structures
class Item:
    def __init__(self, id: int, name: str, description: str, rating: float, **kwargs):
        self.id = id
        self.name = name
        self.description = description
        self.rating = rating
        self.genre = kwargs.get('genre', [])
        self.category = kwargs.get('category', [])
        self.artist = kwargs.get('artist', '')
        self.year = kwargs.get('year', 0)
        self.price = kwargs.get('price', 0.0)
        # API specific fields
        self.poster_url = kwargs.get('poster_url')
        self.image_url = kwargs.get('image_url')
        self.preview_url = kwargs.get('preview_url')
        self.spotify_url = kwargs.get('spotify_url')

class Dataset:
    def __init__(self):
        self.movies: List[Item] = []
        self.music: List[Item] = []
        self.products: List[Item] = []

# ... (get_sample_data function remains the same, skipping to save space) ...

def get_expanded_products() -> List[Item]:
    """Get expanded product sample data with diverse categories."""
    return [
        # Smartphones (Added based on user request)
        Item(101, "iPhone 15 Pro", "Apple's latest flagship with titanium design and A17 Pro chip", 9.4, category=["Electronics", "Smartphone", "Apple", "Phone"], price=999),
        Item(102, "Samsung Galaxy S24 Ultra", "Ultimate Android experience with S Pen and AI features", 9.3, category=["Electronics", "Smartphone", "Android", "Phone"], price=1299),
        Item(103, "Google Pixel 8 Pro", "The AI-first phone with amazing camera capabilities", 9.0, category=["Electronics", "Smartphone", "Android", "Phone"], price=999),
        
        # Audio Equipment
        Item(1, "Sony WH-1000XM5", "Premium noise-cancelling wireless headphones with exceptional sound quality and 30-hour battery", 9.0, category=["Audio", "Headphones", "Wireless"], price=399),
        # ... (rest of the products) ...
        Item(2, "Bose QuietComfort 45", "Comfortable wireless headphones with legendary noise cancellation and premium sound", 8.8, category=["Audio", "Headphones", "Wireless"], price=329),
        Item(3, "Apple AirPods Pro", "Premium wireless earbuds with active noise cancellation and spatial audio support", 8.7, category=["Audio", "Earbuds", "Wireless"], price=249),
        Item(4, "JBL Flip 6", "Portable waterproof Bluetooth speaker with powerful bass and 12-hour playtime", 8.5, category=["Audio", "Speaker", "Portable"], price=129),
        Item(5, "Audio-Technica ATH-M50x", "Professional studio monitor headphones with exceptional clarity", 8.9, category=["Audio", "Headphones", "Wired"], price=149),
        
        # Computers & Laptops
        Item(6, "Apple MacBook Pro M3", "Powerful laptop with M3 chip, perfect for creative professionals and developers", 9.2, category=["Computers", "Laptop", "Premium"], price=1999),
        Item(7, "Dell XPS 15", "High-performance laptop with stunning 4K display and powerful Intel processor", 8.9, category=["Computers", "Laptop"], price=1499),
        Item(8, "Lenovo ThinkPad X1", "Business laptop with excellent keyboard and long battery life", 8.7, category=["Computers", "Laptop", "Business"], price=1299),
        Item(9, "iPad Air", "Versatile tablet with M1 chip for work and entertainment", 8.8, category=["Computers", "Tablet"], price=599),
        
        # Smart Devices
        Item(10, "Amazon Echo Dot", "Smart speaker with Alexa for voice control and smart home integration", 8.2, category=["Smart Home", "Speaker"], price=49),
        Item(11, "Google Nest Hub", "Smart display with Google Assistant for hands-free help at home", 8.4, category=["Smart Home", "Display"], price=99),
        Item(12, "Philips Hue Starter Kit", "Smart LED light bulbs with millions of colors and app control", 8.6, category=["Smart Home", "Lighting"], price=199),
        
        # E-Readers & Tablets  
        Item(13, "Kindle Paperwhite", "E-reader with glare-free display, waterproof design, and weeks of battery life", 8.8, category=["Reading", "E-Reader"], price=139),
        Item(14, "Kindle Oasis", "Premium e-reader with 7-inch display and ergonomic design", 8.9, category=["Reading", "E-Reader", "Premium"], price=249),
        
        # Gaming
        Item(15, "PlayStation 5", "Next-gen gaming console with stunning graphics and exclusive games", 9.1, category=["Gaming", "Console"], price=499),
        Item(16, "Xbox Series X", "Powerful gaming console with Game Pass library access", 9.0, category=["Gaming", "Console"], price=499),
        Item(17, "Nintendo Switch OLED", "Versatile gaming console perfect for handheld and TV gaming", 8.8, category=["Gaming", "Console", "Portable"], price=349),
        Item(18, "Logitech G Pro Wireless", "Professional gaming mouse with ultra-lightweight design", 8.7, category=["Gaming", "Mouse"], price=129),
        
        # Cameras & Photography
        Item(19, "Sony A7 III", "Full-frame mirrorless camera for professionals and enthusiasts", 9.3, category=["Camera", "Photography", "Professional"], price=1999),
        Item(20, "Canon EOS R6", "Versatile full-frame camera with excellent autofocus", 9.1, category=["Camera", "Photography"], price=2499),
        Item(21, "GoPro HERO 11", "Action camera with 5.3K video and waterproof design", 8.6, category=["Camera", "Action"], price=399),
        
        # Fitness & Wearables
        Item(22, "Apple Watch Series 9", "Advanced smartwatch with health tracking and fitness features", 9.0, category=["Wearable", "Smartwatch", "Fitness"], price=399),
        Item(23, "Fitbit Charge 6", "Fitness tracker with heart rate monitoring and GPS", 8.4, category=["Wearable", "Fitness"], price=159),
        Item(24, "Garmin Forerunner 255", "Advanced GPS running watch for serious athletes", 8.8, category=["Wearable", "Fitness", "GPS"], price=349),
        
        # Home & Kitchen
        Item(25, "Instant Pot Duo", "Multi-functional pressure cooker for quick and easy meals", 8.7, category=["Kitchen", "Appliance"], price=89),
        Item(26, "Dyson V15", "Powerful cordless vacuum with laser detection technology", 9.0, category=["Home", "Vacuum", "Cordless"], price=699),
        Item(27, "Nespresso Vertuo", "Coffee maker with one-touch brewing and variety of capsules", 8.5, category=["Kitchen", "Coffee"], price=179),
        
        # Office & Productivity
        Item(28, "Herman Miller Aeron", "Ergonomic office chair for all-day comfort", 9.2, category=["Office", "Furniture", "Premium"], price=1395),
        Item(29, "LG 34-inch Ultrawide", "Curved ultrawide monitor perfect for productivity and gaming", 8.9, category=["Office", "Monitor"], price=599),
        Item(30, "Logitech MX Master 3", "Premium wireless mouse designed for productivity", 8.8, category=["Office", "Mouse"], price=99),
    ]

# Utility functions
def calculate_similarity(item1: Item, item2: Item, category: str) -> float:
    # ... (code same as before) ...
    return 0.5  # Placeholder for diff snippet context matching

def find_recommendations(query: str, category: str, dataset: Dataset) -> Optional[Dict[str, Any]]:
    # API integrations removed - Local search only
    print("DEBUG: Using local search")
    items = getattr(dataset, category, None)
    query_lower = query.lower()
    
    # If the query is just the category name (e.g. "movies"), return top items
    if query_lower in [category, category[:-1], f"show me {category}", f"recommend {category}"]:
        if items:
            # Sort by rating and return top ones
            sorted_items = sorted(items, key=lambda x: (x.rating or 0), reverse=True)
            top_items = sorted_items[:5]
            # Use the first one as "matched" for display purposes
            return {"matched": top_items[0], "recommendations": top_items[1:4]}

    matched_item = None
    if items:
        # Find exact match
        for item in items:
            if query_lower in item.name.lower() or (hasattr(item, 'artist') and item.artist and query_lower in item.artist.lower()):
                matched_item = item
                break

        # Find by description or tags
        if not matched_item:
            for item in items:
                if (query_lower in item.description.lower() or
                    (item.genre and any(query_lower in g.lower() for g in item.genre)) or
                    (item.category and any(query_lower in c.lower() for c in item.category))):
                    matched_item = item
                    break

        if matched_item:
            recommendations = []
            for item in items:
                if item.id != matched_item.id:
                    similarity = calculate_similarity(matched_item, item, category)
                    recommendations.append((item, similarity))

            recommendations.sort(key=lambda x: x[1], reverse=True)
            top_recommendations = [item for item, _ in recommendations[:3]]

            return {"matched": matched_item, "recommendations": top_recommendations}
    
    return None

def detect_category(query: str, dataset: Dataset) -> str:
    query_lower = query.lower()
    
    # 1. Check keywords first
    movie_keywords = ['movie', 'film', 'watch', 'cinema', 'director']
    music_keywords = ['song', 'music', 'artist', 'album', 'listen', 'band']
    product_keywords = ['buy', 'purchase', 'product', 'price', 'electronics', 'gadget', 'phone']
    
    if any(kw in query_lower for kw in movie_keywords):
        return 'movies'
    if any(kw in query_lower for kw in music_keywords):
        return 'music'
    if any(kw in query_lower for kw in product_keywords):
        return 'products'
        
    # 2. Check content matches in dataset
    if dataset:
        # Check Movies
        for item in dataset.movies:
            if query_lower in item.name.lower():
                return 'movies'
        # Check Products
        for item in dataset.products:
            if query_lower in item.name.lower():
                return 'products'
        # Check Music
        for item in dataset.music:
            if query_lower in item.name.lower() or (item.artist and query_lower in item.artist.lower()):
                return 'music'
                
    # Default fallback
    return 'general'

def display_item(item: Item, category: str, show_feedback: bool = True):
    col1, col2 = st.columns([3, 1])

    with col1:
        st.subheader(f"⭐ {item.name}")
        if hasattr(item, 'artist') and item.artist:
            st.write(f"🎤 by {item.artist}")
        st.write(item.description)

        tags = []
        if item.genre:
            tags.extend(item.genre)
        if item.category:
            tags.extend(item.category)

        if tags:
            st.write(" ".join([f"`{tag}`" for tag in tags]))
            
        # Display images from API
        if hasattr(item, 'poster_url') and item.poster_url:
             st.image(item.poster_url, width=100)
        if hasattr(item, 'image_url') and item.image_url:
             st.image(item.image_url, width=100)
             
        # Display links
        if hasattr(item, 'spotify_url') and item.spotify_url:
            st.markdown(f"[Listen on Spotify]({item.spotify_url})")

    with col2:
        # Guard against None ratings
        st.metric("Rating", f"{item.rating}/10" if (item.rating is not None) else "N/A")

    if show_feedback:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("👍 Like", key=f"like_{item.name}_{category}"): # Changed ID to Name for API items stability
                st.success("Thanks!")
        with col2:
            if st.button("👎 Pass", key=f"dislike_{item.name}_{category}"):
                st.info("Passed.")

    # Defensive checks for optional numeric fields
    if getattr(item, 'price', None) is not None and item.price > 0:
        st.write(f"💰 ${item.price}")

    if getattr(item, 'year', None) is not None and item.year > 0:
        st.write(f"📅 Released: {item.year}")

# Main Streamlit UI
def main():
    st.set_page_config(page_title="AI Recommendation Chatbot", page_icon="🤖", layout="wide")
    
    # Initialize services
    
    # Initialize dataset if not present
    if 'dataset' not in st.session_state:
        dataset = Dataset()
        
        # 1. Load Movies from JSON
        try:
            with open(os.path.join(os.path.dirname(__file__), 'data', 'clean_dataset.json'), 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Convert dict items to Item objects
                dataset.movies = []
                for item in data.get('movies', []):
                    # Generate deterministic rating if missing
                    if item.get('rating') is None:
                        # Hash name to get a consistent float between 6.0 and 9.5
                        pseudo_rating = 6.0 + (abs(hash(item.get('name', ''))) % 36) / 10.0
                        item['rating'] = round(pseudo_rating, 1)
                    dataset.movies.append(Item(**item))
                print(f"DEBUG: Loaded {len(dataset.movies)} movies")
        except Exception as e:
            st.error(f"Failed to load movies: {e}")
            print(f"ERROR: {e}")

        # 2. Load Music from CSV
        try:
            music_path = os.path.join(os.path.dirname(__file__), 'data', 'music.csv')
            if os.path.exists(music_path):
                dataset.music = load_music_from_csv(music_path)
                print(f"DEBUG: Loaded {len(dataset.music)} music tracks")
        except Exception as e:
             print(f"ERROR loading music: {e}")

        # 3. Load Products (Static)
        dataset.products = get_expanded_products()
        print(f"DEBUG: Loaded {len(dataset.products)} products")
        
        st.session_state.dataset = dataset
    
    st.title("🤖 AI Recommendation Chatbot")
    
    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Ask me for recommendations or chat about movies/music..."):
        # Display user message
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Process input
        response_text = ""
        dataset = st.session_state.get('dataset')
        
        # Check if it's a search query 
        # Relaxed heuristic: if it contains action words OR if we can detect a valid category
        category = detect_category(prompt, dataset)
        is_search = any(kw in prompt.lower() for kw in ['find', 'search', 'recommend', 'looking for', 'show me'])
        
        if is_search or category != 'general':
            # It is a search!
            result = find_recommendations(prompt, category, dataset)
            
            if result:
                item_name = result['matched'].name
                response_text = f"I found **{item_name}** matching your request!\n\n"
                
                # AI advice removed

                
                response_text += "**Top Recommendations:**\n"
                for idx, rec in enumerate(result['recommendations'], 1):
                     response_text += f"{idx}. **{rec.name}** ({rec.rating}/10)\n"
            else:
                if category == 'general':
                    response_text = f"✨ I don't have a local database for {category}. Try searching for movie titles or keywords."
                else:
                    response_text = f"😕 No specific matches for '{prompt}' in {category}."
        else:
            # General chat
            response_text = "I'm a local recommendation bot. I can help you search for movies, music, and products! Try saying 'Recommend me a sci-fi movie'."

        # Display assistant response
        with st.chat_message("assistant"):
            st.markdown(response_text)
        st.session_state.messages.append({"role": "assistant", "content": response_text})

    # Keep the sidebar or bottom section for data stats if needed, 
    # but the main interface is now chat-centric.
    with st.expander("Database Status"):
        if 'dataset' in st.session_state:
            st.write(f"Movies: {len(st.session_state.dataset.movies)}")
            st.write(f"Music: {len(st.session_state.dataset.music)}")
            st.write(f"Products: {len(st.session_state.dataset.products)}")

def load_music_from_csv(csv_path: str, limit: int = 50) -> List[Item]:
    """Load music data from CSV file."""
    try:
        import pandas as pd
        df = pd.read_csv(csv_path)
        
        # Sample random tracks
        if len(df) > limit:
            df = df.sample(n=limit, random_state=42)
        
        music_items = []
        for idx, row in df.iterrows():
            # Extract data from CSV columns
            track_name = str(row.get('track_name', row.get('song', 'Unknown Track')))
            artists = str(row.get('artists', row.get('artist', 'Unknown Artist')))
            album = str(row.get('album_name', ''))
            genre_str = str(row.get('track_genre', ''))
            
            # Parse genre
            genres = [g.strip() for g in genre_str.split(',')] if genre_str and genre_str != 'nan' else []
            
            # Create description
            if album and album != 'nan':
                description = f"Track by {artists} from the album {album}"
            else:
                description = f"Track by {artists}"
            
            # Get year if available
            year = 0
            if 'year' in row and pd.notna(row['year']):
                try:
                    year = int(row['year'])
                except:
                    year = 0
            
            # Create Item
            item = Item(
                id=len(music_items) + 1,
                name=track_name,
                description=description,
                rating=round(7.0 + (hash(track_name) % 30) / 10, 1),  # Generate rating 7.0-9.9
                artist=artists,
                genre=genres,
                year=year
            )
            music_items.append(item)
        
        return music_items
    except Exception as e:
        print(f"Error loading music from CSV: {e}")
        return []

def get_expanded_products() -> List[Item]:
    """Get expanded product sample data with diverse categories."""
    return [
        # Audio Equipment
        Item(1, "Sony WH-1000XM5", "Premium noise-cancelling wireless headphones with exceptional sound quality and 30-hour battery", 9.0, category=["Audio", "Headphones", "Wireless"], price=399),
        Item(2, "Bose QuietComfort 45", "Comfortable wireless headphones with legendary noise cancellation and premium sound", 8.8, category=["Audio", "Headphones", "Wireless"], price=329),
        Item(3, "Apple AirPods Pro", "Premium wireless earbuds with active noise cancellation and spatial audio support", 8.7, category=["Audio", "Earbuds", "Wireless"], price=249),
        Item(4, "JBL Flip 6", "Portable waterproof Bluetooth speaker with powerful bass and 12-hour playtime", 8.5, category=["Audio", "Speaker", "Portable"], price=129),
        Item(5, "Audio-Technica ATH-M50x", "Professional studio monitor headphones with exceptional clarity", 8.9, category=["Audio", "Headphones", "Wired"], price=149),
        
        # Computers & Laptops
        Item(6, "Apple MacBook Pro M3", "Powerful laptop with M3 chip, perfect for creative professionals and developers", 9.2, category=["Computers", "Laptop", "Premium"], price=1999),
        Item(7, "Dell XPS 15", "High-performance laptop with stunning 4K display and powerful Intel processor", 8.9, category=["Computers", "Laptop"], price=1499),
        Item(8, "Lenovo ThinkPad X1", "Business laptop with excellent keyboard and long battery life", 8.7, category=["Computers", "Laptop", "Business"], price=1299),
        Item(9, "iPad Air", "Versatile tablet with M1 chip for work and entertainment", 8.8, category=["Computers", "Tablet"], price=599),
        
        # Smart Devices
        Item(10, "Amazon Echo Dot", "Smart speaker with Alexa for voice control and smart home integration", 8.2, category=["Smart Home", "Speaker"], price=49),
        Item(11, "Google Nest Hub", "Smart display with Google Assistant for hands-free help at home", 8.4, category=["Smart Home", "Display"], price=99),
        Item(12, "Philips Hue Starter Kit", "Smart LED light bulbs with millions of colors and app control", 8.6, category=["Smart Home", "Lighting"], price=199),
        
        # E-Readers & Tablets  
        Item(13, "Kindle Paperwhite", "E-reader with glare-free display, waterproof design, and weeks of battery life", 8.8, category=["Reading", "E-Reader"], price=139),
        Item(14, "Kindle Oasis", "Premium e-reader with 7-inch display and ergonomic design", 8.9, category=["Reading", "E-Reader", "Premium"], price=249),
        
        # Gaming
        Item(15, "PlayStation 5", "Next-gen gaming console with stunning graphics and exclusive games", 9.1, category=["Gaming", "Console"], price=499),
        Item(16, "Xbox Series X", "Powerful gaming console with Game Pass library access", 9.0, category=["Gaming", "Console"], price=499),
        Item(17, "Nintendo Switch OLED", "Versatile gaming console perfect for handheld and TV gaming", 8.8, category=["Gaming", "Console", "Portable"], price=349),
        Item(18, "Logitech G Pro Wireless", "Professional gaming mouse with ultra-lightweight design", 8.7, category=["Gaming", "Mouse"], price=129),
        
        # Cameras & Photography
        Item(19, "Sony A7 III", "Full-frame mirrorless camera for professionals and enthusiasts", 9.3, category=["Camera", "Photography", "Professional"], price=1999),
        Item(20, "Canon EOS R6", "Versatile full-frame camera with excellent autofocus", 9.1, category=["Camera", "Photography"], price=2499),
        Item(21, "GoPro HERO 11", "Action camera with 5.3K video and waterproof design", 8.6, category=["Camera", "Action"], price=399),
        
        # Fitness & Wearables
        Item(22, "Apple Watch Series 9", "Advanced smartwatch with health tracking and fitness features", 9.0, category=["Wearable", "Smartwatch", "Fitness"], price=399),
        Item(23, "Fitbit Charge 6", "Fitness tracker with heart rate monitoring and GPS", 8.4, category=["Wearable", "Fitness"], price=159),
        Item(24, "Garmin Forerunner 255", "Advanced GPS running watch for serious athletes", 8.8, category=["Wearable", "Fitness", "GPS"], price=349),
        
        # Home & Kitchen
        Item(25, "Instant Pot Duo", "Multi-functional pressure cooker for quick and easy meals", 8.7, category=["Kitchen", "Appliance"], price=89),
        Item(26, "Dyson V15", "Powerful cordless vacuum with laser detection technology", 9.0, category=["Home", "Vacuum", "Cordless"], price=699),
        Item(27, "Nespresso Vertuo", "Coffee maker with one-touch brewing and variety of capsules", 8.5, category=["Kitchen", "Coffee"], price=179),
        
        # Office & Productivity
        Item(28, "Herman Miller Aeron", "Ergonomic office chair for all-day comfort", 9.2, category=["Office", "Furniture", "Premium"], price=1395),
        Item(29, "LG 34-inch Ultrawide", "Curved ultrawide monitor perfect for productivity and gaming", 8.9, category=["Office", "Monitor"], price=599),
        Item(30, "Logitech MX Master 3", "Premium wireless mouse designed for productivity", 8.8, category=["Office", "Mouse"], price=99),
    ]

# End of application code

if __name__ == "__main__":
    main()
