# 🤖 AI Recommendation Chatbot (Local Version)

A fast, privacy-focused recommendation chatbot that runs entirely locally. It helps users discover movies, music, and products using a built-in dataset and a modern, card-based web interface.

## ✨ Features

- **Modern UI**: A rich chat interface with support for recommendation cards, badges, and dynamic styling.
- **Movies**: Search and get recommendations from a curated list of popular films (e.g., "Pacific Rim", "Inception").
- **Music**: Discover tracks and artists from a local music database.
- **Products**: Find recommendations for electronics, gadgets, and home appliances.
- **Smart Search**: Understands natural language queries like "Recommend me a sci-fi movie" or browse by category ("Music", "Movies").
- **Local-Only**: No API keys required. Fast and reliable.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher installed on your system.

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/07Jatin/Recommendation-system-chatbot-
    cd Recommendation-system-chatbot-
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### Running the App

Start the Flask server:

```bash
python server.py
```

The app will open automatically in your default web browser at `http://localhost:5000`.

## 📖 How to Use

1.  **Type a query** in the chat box.
2.  **Examples**:
    - "Show me some sci-fi movies"
    - "Pacific Rim"
    - "Find pop music"
    - "Movies" (to browse top rated)
3.  The bot will display recommendation cards for matches. Hover over cards for more info!

## 📂 Project Structure

- **`server.py`**: The Flask backend handling data loading and search logic.
- **`templates/index.html`**: The HTML structure of the chat interface.
- **`static/`**:
    - `style.css`: Custom dark/light mode styling.
    - `script.js`: Frontend logic for chat and API interaction.
- **`data/`**: Directory containing the local datasets.
- **`utils.py`**: Utility functions for data processing.

## 🛠️ Data Sources

- **Movies**: Sourced from a cleaned subset of the TMDB 5000 Movies dataset.
- **Music**: Tracks loaded from `data/music.csv`.
- **Products**: A curated static list of popular electronics.

## 🤝 Contributing

Feel free to open an issue or submit a pull request!
