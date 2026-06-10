import os
import asyncio
import schedule
import time
import logging
from dotenv import load_dotenv
from datetime import datetime, timedelta

from news_scraper import NewsScraperBot
from telegram_notifier import TelegramNotifier
from email_notifier import EmailNotifier

# Load environment variables
load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class StockNewsBot:
    """Main bot orchestrator"""
    
    def __init__(self):
        self.news_scraper = NewsScraperBot()
        self.telegram = TelegramNotifier()
        self.email = EmailNotifier()
        self.last_news_ids = set()
        self.check_interval = 3600  # Check every hour
    
    async def check_and_notify(self):
        """Check for news and send notifications"""
        logger.info("🤖 Starting news check...")
        
        try:
            # Get all news
            news_list = self.news_scraper.get_all_news()
            
            # Filter out already notified news
            new_news = [n for n in news_list if n.get('title') not in self.last_news_ids]
            
            if new_news:
                logger.info(f"Found {len(new_news)} new articles")
                
                # Send individual alerts
                for news in new_news[:3]:  # Limit to 3 individual alerts
                    await self.telegram.send_news_alert(news)
                    self.email.send_news_alert(news)
                    self.last_news_ids.add(news.get('title'))
                    await asyncio.sleep(1)  # Rate limit
                
                # Send summary
                await self.telegram.send_summary(new_news)
                self.email.send_summary(new_news)
            else:
                logger.info("No new articles found")
        
        except Exception as e:
            logger.error(f"Error in check_and_notify: {e}")
            await self.telegram.send_message(f"❌ Fehler im Bot: {str(e)}")
    
    def schedule_checks(self):
        """Schedule periodic checks"""
        schedule.every(1).hour.do(lambda: asyncio.run(self.check_and_notify()))
        logger.info("✅ News checks scheduled every hour")
    
    async def run_async(self):
        """Run the bot continuously"""
        logger.info("🚀 Stock News Bot started!")
        
        # Send startup message
        await self.telegram.send_message("✅ Stock News Bot erfolgreich gestartet!")
        
        self.schedule_checks()
        
        # Run scheduler
        while True:
            schedule.run_pending()
            await asyncio.sleep(60)
    
    def run(self):
        """Run the bot (synchronous wrapper)"""
        asyncio.run(self.run_async())

if __name__ == "__main__":
    bot = StockNewsBot()
    
    # Test: Send test messages
    print("📧 Sending test messages...")
    print("Note: Make sure .env file is properly configured!")
    
    try:
        # Test Telegram
        asyncio.run(bot.telegram.send_message("✅ Telegram connection test successful!"))
        
        # Test Email
        test_news = {
            'title': 'Test Article: DAX steigt um 2%',
            'source': 'Test Source',
            'link': 'https://example.com',
            'keyword_match': 'Test'
        }
        bot.email.send_news_alert(test_news)
        
        print("✅ Test messages sent!")
        print("\n🚀 Starting bot in continuous mode...")
        
        # Start bot
        bot.run()
    
    except Exception as e:
        logger.error(f"Error starting bot: {e}")
        print(f"❌ Error: {e}")
