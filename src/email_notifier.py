import os
import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmailNotifier:
    """Send notifications via Email"""
    
    def __init__(self):
        self.sender_email = os.getenv('EMAIL_SENDER')
        self.sender_password = os.getenv('EMAIL_PASSWORD')
        self.recipient_email = os.getenv('EMAIL_RECIPIENT')
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', 587))
    
    def send_email(self, subject, html_body):
        """Send email with HTML content"""
        try:
            message = MIMEMultipart('alternative')
            message['Subject'] = subject
            message['From'] = self.sender_email
            message['To'] = self.recipient_email
            
            html_part = MIMEText(html_body, 'html')
            message.attach(html_part)
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)
            
            logger.info(f"Email sent successfully to {self.recipient_email}")
            return True
        
        except smtplib.SMTPAuthenticationError:
            logger.error("SMTP Authentication failed - check email/password")
            return False
        except Exception as e:
            logger.error(f"Error sending email: {e}")
            return False
    
    def send_news_alert(self, news_item):
        """Send formatted news alert via email"""
        subject = f"📰 Aktienalarm: {news_item.get('title', 'Neue Nachricht')[:60]}"
        html_body = self._format_news_html(news_item)
        return self.send_email(subject, html_body)
    
    def _format_news_html(self, news_item):
        """Format news item as HTML email"""
        title = news_item.get('title', 'Keine Überschrift')
        source = news_item.get('source', 'Unbekannt')
        link = news_item.get('link', '#')
        keyword = news_item.get('keyword_match', '')
        published = news_item.get('published', datetime.now().isoformat())
        
        html = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f5f5f5; padding: 20px;">
                <div style="background-color: white; padding: 20px; border-radius: 8px; max-width: 600px;">
                    <h2 style="color: #1f77d2;">📰 {title}</h2>
                    
                    <p><strong>🔖 Keyword Match:</strong> {keyword}</p>
                    <p><strong>📌 Quelle:</strong> {source}</p>
                    <p><strong>⏰ Veröffentlicht:</strong> {published}</p>
                    
                    <p><a href="{link}" style="background-color: #1f77d2; color: white; padding: 10px 20px; text-decoration: none; border-radius: 4px; display: inline-block;">
                        Zum Artikel
                    </a></p>
                    
                    <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                    <p style="color: #888; font-size: 12px;">
                        Stock News Bot • Automatisierte Benachrichtigungen
                    </p>
                </div>
            </body>
        </html>
        """
        return html
    
    def send_summary(self, news_list):
        """Send summary of multiple news items"""
        subject = f"📊 Stock News Summary - {len(news_list)} neue Artikel"
        
        html_items = ""
        for i, news in enumerate(news_list[:10], 1):
            title = news.get('title', '')
            link = news.get('link', '#')
            html_items += f'<li><a href="{link}">{title}</a></li>\n'
        
        if not html_items:
            html_items = "<li>Keine neuen relevanten Nachrichten</li>"
        
        html = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f5f5f5; padding: 20px;">
                <div style="background-color: white; padding: 20px; border-radius: 8px; max-width: 600px;">
                    <h1 style="color: #1f77d2;">📊 Stock News Summary</h1>
                    <p>Guten Tag,</p>
                    <p>hier ist Ihre tägliche Zusammenfassung der relevan Aktienmeldungen:</p>
                    
                    <h3>Artikel ({len(news_list)}):</h3>
                    <ul>
                        {html_items}
                    </ul>
                    
                    <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                    <p style="color: #888; font-size: 12px;">
                        Stock News Bot • Automatisierte Benachrichtigungen • {datetime.now().strftime('%d.%m.%Y %H:%M')}
                    </p>
                </div>
            </body>
        </html>
        """
        return self.send_email(subject, html)
