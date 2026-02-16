# פקודות התקנה - Yad2 Apartment Finder Bot

## 📦 התקנת Python Packages

### התקנה בסיסית (לפי requirements.txt)
```bash
pip install -r requirements.txt
```

### התקנה ידנית של כל חבילה
```bash
pip install playwright==1.41.2
pip install playwright-stealth==1.0.6
pip install aiohttp==3.9.3
```

### התקנת דפדפן Chromium עבור Playwright
```bash
playwright install chromium
```

### התקנת תלויות מערכת עבור Chromium (Linux/GitHub Actions)
```bash
playwright install-deps chromium
```

---

## 🐳 התקנה עם Virtual Environment (מומלץ)

### Windows
```bash
# יצירת virtual environment
python -m venv venv

# הפעלה
venv\Scripts\activate

# התקנת חבילות
pip install -r requirements.txt
playwright install chromium
```

### Linux / macOS
```bash
# יצירת virtual environment
python3 -m venv venv

# הפעלה
source venv/bin/activate

# התקנת חבילות
pip install -r requirements.txt
playwright install chromium
```

---

## 🔧 בדיקת התקנה

### בדוק שהכל מותקן נכון:
```bash
python -c "import playwright; import playwright_stealth; import aiohttp; print('All packages installed successfully!')"
```

### בדוק גרסת Python (דרוש 3.8+):
```bash
python --version
```

---

## 🚀 הרצת הבוט

### הרצה מקומית עם משתני סביבה
```bash
export YAD2_SEARCH_URL="https://www.yad2.co.il/realestate/rent?city=5000"
export TELEGRAM_BOT_TOKEN="your_bot_token"
export TELEGRAM_CHAT_ID="your_chat_id"

python apartment_finder.py
```

### הרצה עם קובץ .env (דרוש python-dotenv)
```bash
pip install python-dotenv

# יצור קובץ .env
cp .env.example .env

# ערוך את .env עם הערכים שלך
nano .env

# הרץ
python apartment_finder.py
```

---

## 🐧 התקנה על Ubuntu/Debian

```bash
# עדכן את המערכת
sudo apt update && sudo apt upgrade -y

# התקן Python ו-pip
sudo apt install python3 python3-pip python3-venv -y

# התקן תלויות מערכת עבור Playwright
sudo apt install -y \
    libnss3 \
    libnspr4 \
    libdbus-1-3 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2

# יצור פרויקט
mkdir yad2-bot && cd yad2-bot

# יצור virtual environment
python3 -m venv venv
source venv/bin/activate

# התקן חבילות
pip install playwright playwright-stealth aiohttp
playwright install chromium
playwright install-deps chromium
```

---

## 🍎 התקנה על macOS

```bash
# התקן Homebrew אם לא מותקן
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# התקן Python
brew install python

# יצור פרויקט
mkdir yad2-bot && cd yad2-bot

# יצור virtual environment
python3 -m venv venv
source venv/bin/activate

# התקן חבילות
pip install playwright playwright-stealth aiohttp
playwright install chromium
```

---

## 🪟 התקנה על Windows

```powershell
# בדוק שPython מותקן
python --version

# אם לא מותקן, הורד מ:
# https://www.python.org/downloads/

# יצור תיקייה
mkdir yad2-bot
cd yad2-bot

# יצור virtual environment
python -m venv venv

# הפעל
venv\Scripts\activate

# התקן חבילות
pip install playwright playwright-stealth aiohttp
playwright install chromium
```

---

## 📋 רשימת תלויות מלאה

| חבילה | גרסה | תיאור |
|-------|------|--------|
| playwright | 1.41.2 | אוטומציה של דפדפן |
| playwright-stealth | 1.0.6 | עקיפת זיהוי אוטומציה |
| aiohttp | 3.9.3 | HTTP client אסינכרוני |

### תלויות נוספות (מותקנות אוטומטית):
- greenlet
- typing-extensions
- pyee
- websockets

---

## 🔍 פתרון בעיות התקנה

### שגיאה: "playwright not found"
```bash
# התקן מחדש
pip uninstall playwright
pip install playwright==1.41.2
playwright install chromium
```

### שגיאה: "Permission denied"
```bash
# Linux/Mac - הרץ עם הרשאות
sudo playwright install-deps
```

### שגיאה: "No module named 'playwright_stealth'"
```bash
pip install playwright-stealth==1.0.6
```

### דפדפן לא מצליח להיפתח על Linux
```bash
# התקן תלויות מערכת חסרות
sudo playwright install-deps chromium
```

---

## 🎯 בדיקת עבודה מהירה

```bash
# בדיקה שהבוט יכול לרוץ
python -c "
import asyncio
from playwright.async_api import async_playwright

async def test():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto('https://www.yad2.co.il')
        print('Success! Playwright works.')
        await browser.close()

asyncio.run(test())
"
```

---

## 📱 התקנה על Raspberry Pi

```bash
# עדכן מערכת
sudo apt update && sudo apt upgrade -y

# התקן Python 3.9+
sudo apt install python3 python3-pip python3-venv -y

# יצור פרויקט
mkdir yad2-bot && cd yad2-bot
python3 -m venv venv
source venv/bin/activate

# התקן חבילות
pip install playwright playwright-stealth aiohttp

# התקן Chromium (לוקח זמן)
playwright install chromium
sudo playwright install-deps chromium

# אם יש בעיות זיכרון, הוסף swap:
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

---

## ☁️ התקנה על שרתים בענן

### AWS EC2 / Google Cloud / Azure

```bash
# התחבר לשרת
ssh user@your-server

# התקן תלויות
sudo apt update
sudo apt install python3 python3-pip python3-venv -y

# העתק קבצים
git clone https://github.com/your-username/yad2-bot.git
cd yad2-bot

# התקן
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
sudo playwright install-deps chromium

# הגדר משתני סביבה
export YAD2_SEARCH_URL="..."
export TELEGRAM_BOT_TOKEN="..."
export TELEGRAM_CHAT_ID="..."

# הרץ
python apartment_finder.py
```

---

## 🔄 עדכון הבוט

```bash
# משוך שינויים
git pull

# עדכן חבילות
pip install -r requirements.txt --upgrade

# עדכן דפדפן
playwright install chromium
```

---

## 🗑️ הסרת התקנה

```bash
# הסר virtual environment
deactivate
rm -rf venv

# הסר חבילות גלובליות
pip uninstall playwright playwright-stealth aiohttp -y

# הסר דפדפנים של Playwright
rm -rf ~/.cache/ms-playwright
```

---

זהו! עם הפקודות האלה אמור הבוט לרוץ על כל פלטפורמה 🚀
