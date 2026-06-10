import os
import logging
from telegram import Bot
from telegram.error import TelegramError
import asyncio

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TelegramNotifier:
    """Send notifications via Telegram"""
    
    def __init__(self, token=None, chat_id=None):
        self.token = token or os.getenv('TELEGRAM_BOT_TOKEN')
        self.chat_id = chat_id or os.getenv('TELEGRAM_CHAT_ID')
        self.bot = Bot(token=self.token)
    
    async def send_message(self, text, parse_mode='HTML'):
        """Send a message via Telegram"""
        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=text,
                parse_mode=parse_mode
            )
            logger.info(f"Telegram message sent successfully")
            return True
        except TelegramError as e:
            logger.error(f"Error sending Telegram message: {e}")
            return False
    
    async def send_news_alert(self, news_item):
        """Send formatted news alert"""
        message = self._format_news(news_item)
        return await self.send_message(message)
    
    def _format_news(self, news_item):
        """Format news item for Telegram"""
        title = news_item.get('title', 'Keine Überschrift')
        source = news_item.get('source', 'Unbekannt')
        link = news_item.get('link', '#')
        keyword = news_item.get('keyword_match', '')
        
        message = f"""
📰 <b>{title}</b>

🔖 <b>Keyword:</b> {keyword}
📌 <b>Quelle:</b> {source}
🔗 <a href="{link}">Zum Artikel</a>
        """
        return message.strip()
    
    async def send_summary(self, news_list):
        """Send summary of multiple news items"""
        if not news_list:
            message = "📊 Keine neuen relevanten Nachrichten gefunden."
        else:
            message = f"📊 <b>{len(news_list)} neue Nachrichten gefunden:</b>\n\n"
            for i, news in enumerate(news_list[:5], 1):
                title = news.get('title', '')[:50]
                message += f"{i}. {title}...\n"
        
        return await self.send_message(message)
