# Stock News Bot 📈

Ein automatisierter Bot, der das Internet nach Aktien-Nachrichten, Gewinnwarnungen und relevanten Börsenmeldungen durchsucht und dich per **Telegram und Email** benachrichtigt.

## Features

✅ Automatisches Scraping von Finanz-Nachrichten  
✅ Keyword-Filtering (Gewinnwarnungen, Quartalsergebnisse, etc.)  
✅ **Telegram-Benachrichtigungen** in Echtzeit  
✅ **Email-Alerts** mit formatiertem HTML  
✅ Tägliche/stündliche Zusammenfassungen  
✅ Duplicate-Detection  
✅ Fehlerbehandlung & Logging  

## Installation

### 1. Voraussetzungen
- Python 3.8+
- pip
- Email-Konto (Gmail empfohlen)
- Telegram-Bot (kostenlos von @BotFather)

### 2. Repository klonen & Dependencies installieren
```bash
cd e:/KI\ Projekte/stock-news-bot
pip install -r requirements.txt
```

### 3. .env-Datei erstellen

Kopiere `.env.example` zu `.env` und fülle deine Daten ein:

```bash
cp .env.example .env
```

Öffne `.env` und trage ein:

#### Telegram Bot einrichten:
1. Öffne Telegram und suche nach `@BotFather`
2. Schreibe `/start`
3. Schreibe `/newbot`
4. Folge den Anweisungen und erhalte einen **Token**
5. Schreibe `/start` auf den neu erstellten Bot
6. Öffne: `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`
7. Kopiere deine `chat_id` von der JSON-Response

#### Gmail einrichten:
1. Aktiviere 2-Faktor-Authentifizierung in deinem Google-Konto
2. Erstelle ein **App-Passwort**: https://myaccount.google.com/apppasswords
3. Kopiere das 16-stellige Passwort

**Beispiel .env:**
```
TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklmn
TELEGRAM_CHAT_ID=987654321
EMAIL_SENDER=deine@gmail.com
EMAIL_PASSWORD=abcd efgh ijkl mnop
EMAIL_RECIPIENT=empfaenger@example.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

## Verwendung

### Bot starten (Continuous Mode):
```bash
python src/bot.py
```

Der Bot wird gestartet und:
- Sendet eine Startup-Nachricht
- Überprüft jede Stunde auf neue Nachrichten
- Sendet Telegram & Email Alerts
- Läuft kontinuierlich im Hintergrund

### Manuelle Tests:
```bash
python src/bot.py
```

Der Bot testet die Verbindungen und startet dann.

## Architektur

```
stock-news-bot/
├── src/
│   ├── bot.py              # Hauptbot-Orchestrator
│   ├── news_scraper.py     # News-Collection
│   ├── telegram_notifier.py # Telegram-Integration
│   └── email_notifier.py   # Email-Integration
├── requirements.txt         # Dependencies
├── .env                     # Konfiguration (lokal)
├── .env.example            # Beispiel-Konfiguration
└── README.md               # Diese Datei
```

## Nachrichten-Keywords

Der Bot sucht standardmäßig nach:
- Gewinnwarnungen
- Profit Warnings
- Quartalsergebnisse (Q1, Q2, Q3, Q4)
- Übernahmen
- Dividenden
- Börseneinführungen (IPO)

Diese können in `src/news_scraper.py` angepasst werden.

## Fehlerbehebung

### "ModuleNotFoundError: No module named 'telegram'"
```bash
pip install python-telegram-bot==20.7
```

### "SMTP Authentication failed"
- Überprüfe dein Gmail-Passwort (App-Passwort, nicht normales Passwort!)
- Aktiviere "Unsichere Apps" (weniger empfohlen)

### "Telegram API Error"
- Überprüfe Bot-Token in .env
- Überprüfe Chat-ID (muss numerisch sein)
- Starte den Bot einmal neu: `python src/bot.py`

## Erweiterte Konfiguration

### Verschiedene Index-Überwachung:
Passe die Keywords in `src/news_scraper.py` an:
```python
self.keywords = [
    "SAP", "Siemens", "BMW",  # Deutsche Aktien
    "Apple", "Tesla",          # US Aktien
]
```

### Check-Intervall ändern:
In `src/bot.py`:
```python
schedule.every(30).minutes.do(...)  # Alle 30 Minuten
```

## Roadmap

- [ ] Telegram-Commands (/status, /settings, /unsubscribe)
- [ ] Datenbank für News-Historie
- [ ] Discord-Integration
- [ ] Slack-Integration
- [ ] Web-Dashboard
- [ ] Paper Trading Integration
- [ ] Sentiment-Analyse der Nachrichten

## Sicherheit

⚠️ **Wichtig:**
- `.env` niemals in Git committen!
- Nutze App-Spezifische Passwörter (nicht dein Hauptpasswort)
- Überprüfe regelmäßig die Bot-Logs

## Lizenz

MIT - Kostenlos verwendbar

## Support

Falls Probleme auftreten:
1. Überprüfe die Logs (Console-Output)
2. Stelle sicher, dass alle .env-Variablen korrekt sind
3. Teste Telegram & Email separat
