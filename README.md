# 🤖 AI Recommendation Chatbot (Local Version)

A fast, privacy-focused recommendation chatbot that runs entirely locally. It helps users discover movies, music, and products using a built-in dataset, without relying on external APIs or internet connectivity.

## ✨ Features

- **Movies**: Search and get recommendations from a curated list of popular films (e.g., "Avatar", "Inception").
- **Music**: Discover tracks and artists from a local music database.
- **Products**: Find recommendations for electronics, gadgets, and home appliances.
- **Smart Search**: Understands natural language queries like "Recommend me a sci-fi movie" or "Find headphones".
- **Local-Only**: No API keys required. Fast and reliable.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher installed on your system.

### Installation

1.  **Clone the repository** (or download the files):
    ```bash
    git clone <repository-url>
    cd recommendation_chatbot
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### Running the App

Run the application using Streamlit:

```bash
streamlit run app.py
```

The app will open automatically in your default web browser at `http://localhost:8501`.

## 📖 How to Use

1.  **Type a query** in the chat box at the bottom.
2.  **Examples**:
    - "Show me some sci-fi movies"
    - "Recommend a good phone"
    - "Find pop music"
    - "Avatar"
3.  The bot will display the best match followed by similar recommendations.
4.  Use the **Like/Pass** buttons to provide feedback (simulated).

## 📂 Project Structure

- **`app.py`**: The main application file containing the Streamlit UI and core logic.
- **`utils.py`**: Utility functions for loading and processing the dataset.
- **`data/`**: Directory containing the local datasets:
    - `clean_dataset.json`: Movie metadata.
    - `music.csv`: Music tracks and artists.
- **`requirements.txt`**: List of Python libraries required.

## 🛠️ Data Sources

- **Movies**: Sourced from a cleaned subset of the TMDB 5000 Movies dataset.
- **Music**: specific tracks loaded from `data/music.csv`.
- **Products**: A curated static list of popular modern electronics and appliances embedded in the app.

## 🤝 Contributing

Feel free to modify the data in `data/clean_dataset.json` or `utils.py` to add your own items!
