import requests
from bs4 import BeautifulSoup
from datetime import datetime
import feedparser
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NewsScraperBot:
    """Scrapes financial news from various sources"""
    
    def __init__(self, keywords=None):
        self.keywords = keywords or [
            # Deutsche Keywords
            "Gewinnwarnung", "Aktienkurs", "Quartalsergebnis", 
            "Übernahme", "Dividende", "Börse", "IPO",
            
            # Englische Keywords
            "profit warning", "earnings warning", "quarterly results",
            "Q1", "Q2", "Q3", "Q4",
            "merger", "acquisition", "dividend", "stock price",
            "earnings", "revenue", "guidance", "outlook",
            "announcement", "trading halt", "delisting",
            "record high", "crash", "plunge", "surge"
        ]
        self.news_cache = set()
    
    def scrape_yahoo_finance(self):
        """Scrape news from Yahoo Finance RSS"""
        try:
            feed = feedparser.parse('https://feeds.bloomberg.com/markets/news.rss')
            news_items = []
            
            for entry in feed.entries[:10]:
                item = {
                    'title': entry.get('title', ''),
                    'link': entry.get('link', ''),
                    'published': entry.get('published', ''),
                    'summary': entry.get('summary', ''),
                    'source': 'Bloomberg'
                }
                news_items.append(item)
            
            return news_items
        except Exception as e:
            logger.error(f"Error scraping Yahoo Finance: {e}")
            return []
    
    def scrape_finanz_de(self):
        """Scrape from Finanz.de (German financial news)"""
        try:
            url = "https://www.finanz.de/"
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            news_items = []
            articles = soup.find_all('article', limit=5)
            
            for article in articles:
                title = article.find('h2')
                link = article.find('a')
                
                if title and link:
                    item = {
                        'title': title.get_text(strip=True),
                        'link': link.get('href', ''),
                        'published': datetime.now().isoformat(),
                        'source': 'Finanz.de'
                    }
                    news_items.append(item)
            
            return news_items
        except Exception as e:
            logger.error(f"Error scraping Finanz.de: {e}")
            return []
    
    def filter_relevant_news(self, all_news):
        """Filter news by keywords"""
        relevant = []
        
        for article in all_news:
            title_lower = article['title'].lower()
            summary_lower = article.get('summary', '').lower()
            
            for keyword in self.keywords:
                if keyword.lower() in title_lower or keyword.lower() in summary_lower:
                    article['keyword_match'] = keyword
                    relevant.append(article)
                    break
        
        return relevant
    
    def get_all_news(self):
        """Collect news from all sources"""
        logger.info("Collecting news from multiple sources...")
        
        all_news = []
        all_news.extend(self.scrape_yahoo_finance())
        all_news.extend(self.scrape_finanz_de())
        
        # Filter for relevance
        relevant_news = self.filter_relevant_news(all_news)
        
        logger.info(f"Found {len(relevant_news)} relevant news items")
        return relevant_news
