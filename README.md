# Reddit Scraper for Kilo Code

## Overview
This is a local desktop application that scrapes Reddit posts and comments to find opportunities where Kilo Code can be mentioned naturally. The application uses HTML scraping to gather data from Reddit and scores the relevance of each post or comment using a local knowledge base.

## Features
- **Scraping**: Scrapes Reddit posts and comments using HTML scraping.
- **Relevance Scoring**: Scores the relevance of posts and comments for Kilo Code.
- **GUI**: Provides a simple GUI using Streamlit.
- **Anti-Ban Strategies**: Implements rate limiting, random delays, and user-agent rotation to avoid bans.

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Dependencies
Install the required dependencies using pip:

```bash
pip install -r requirements.txt
```

### Required Libraries
- `requests`: For making HTTP requests to scrape Reddit.
- `beautifulsoup4`: For parsing HTML content.
- `streamlit`: For the GUI.

## Usage

### Running the Application
To run the application, navigate to the `reddit_scraper` directory and execute the following command:

```bash
python main.py
```

### Using the GUI
1. Enter a search query in the search bar.
2. Click the "Search" button.
3. View the results, which include:
   - URL
   - Subreddit
   - Post title
   - Content snippet
   - Type (post/comment)
   - Time since posted
   - Relevance score (0–100)

## Project Structure

```
reddit_scraper/
├── main.py                  # Main entry point
├── scraper/                 # Scraper module
│   ├── __init__.py
│   └── scraper.py           # Scraper implementation
├── scorer/                  # Relevance scorer module
│   ├── __init__.py
│   └── scorer.py            # Relevance scorer implementation
├── gui/                     # GUI module
│   ├── __init__.py
│   └── gui.py               # GUI implementation
├── data/                    # Data files
│   └── kilo_knowledge.json  # Kilo knowledge base
├── test/                    # Test scripts
│   ├── test_scraper.py
│   └── test_scorer.py
└── README.md                # This file
```

## Modules

### Scraper Module
- **Responsibility**: Scrapes Reddit posts and comments.
- **Features**:
  - HTML scraping using BeautifulSoup.
  - Anti-ban strategies (rate limits, delays, headers).
  - User-agent rotation.

### Relevance Scorer Module
- **Responsibility**: Scores the relevance of posts and comments for Kilo Code.
- **Features**:
  - Uses a local knowledge base for scoring.
  - Computes relevance scores based on keyword matches and contextual relevance.

### GUI Module
- **Responsibility**: Provides a simple GUI for user interaction.
- **Features**:
  - Search bar for user input.
  - Results display with filtering options.

## Testing

### Running Tests
To run the test scripts, navigate to the `reddit_scraper/test` directory and execute the following commands:

```bash
python test_scraper.py
python test_scorer.py
```

### Test Descriptions
- **test_scraper.py**: Tests the functionality of the RedditScraper class.
- **test_scorer.py**: Tests the functionality of the RelevanceScorer class.

## Future Improvements
- **Advanced Scraping**: Use Puppeteer for dynamic content.
- **Enhanced Relevance Scoring**: Incorporate machine learning for better scoring.
- **Support for More Platforms**: Extend the application to support other platforms like Twitter and Hacker News.

## License
This project is licensed under the MIT License. See the LICENSE file for details.