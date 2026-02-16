# 📦 סיכום פרויקט - Yad2 Apartment Finder Bot

## 🎯 מה בנינו?

בוט Python מתקדם שסורק אוטומטית דירות ביד2 ושולח התראות Telegram על דירות חדשות.
הבוט רץ בחינם ב-GitHub Actions כל 20 דקות, עם עמידות מקסימלית לחסימות.

---

## 📂 מבנה הפרויקט

```
yad2-apartment-finder/
│
├── apartment_finder.py          # הסקריפט הראשי (324 שורות)
├── requirements.txt              # תלויות Python
├── seen.json                     # מעקב אחר דירות שנצפו
├── .env.example                  # דוגמה למשתני סביבה
├── .gitignore                    # קבצים להתעלמות
│
├── .github/
│   └── workflows/
│       └── main.yml              # הגדרות GitHub Actions
│
├── README.md                     # תיעוד מקוצר (עברית)
├── SETUP_GUIDE.md                # מדריך התקנה מפורט (עברית)
└── INSTALLATION.md               # פקודות התקנה (עברית)
```

---

## 🔑 תכונות מרכזיות

### 1. עמידות מקסימלית לחסימות
- **Playwright Stealth**: מחקה משתמש אמיתי
- **Browser Context מותאם**: כותרות HTTP, User Agent, Locale ישראלי
- **Geolocation**: מיקום בתל אביב
- **Random Delays**: השהיות אקראיות בין פעולות

### 2. סריקה חכמה
- סורק כל 20 דקות אוטומטית
- שולף: מזהה, מחיר, כתובת, לינק
- משווה מול `seen.json` למניעת כפילויות
- Error handling מקיף

### 3. התראות Telegram
- הודעות מעוצבות ב-HTML
- קישור ישיר למודעה
- Rate limiting בין הודעות
- טיפול בשגיאות API

### 4. GitHub Actions אוטומטי
- רץ כל 20 דקות (חינם!)
- מעדכן אוטומטית את `seen.json`
- Secrets מוצפנים
- לוגים מפורטים

---

## 🛠️ טכנולוגיות שבשימוש

| טכנולוגיה | מטרה | גרסה |
|-----------|------|------|
| **Python** | שפת תכנות | 3.11+ |
| **Playwright** | אוטומציה של דפדפן | 1.41.2 |
| **playwright-stealth** | עקיפת זיהוי בוטים | 1.0.6 |
| **aiohttp** | HTTP client אסינכרוני | 3.9.3 |
| **GitHub Actions** | CI/CD אוטומטי | - |
| **Telegram Bot API** | שליחת התראות | - |

---

## 📊 ארכיטקטורה

```
┌─────────────────────────────────────────────────────────────┐
│                     GitHub Actions                           │
│  (רץ כל 20 דקות, 24/7, בחינם)                              │
└────────────────┬───────────────────────────────────────────┬┘
                 │                                           │
                 ▼                                           ▼
        ┌─────────────────┐                         ┌──────────────┐
        │  apartment_      │                         │  seen.json   │
        │  finder.py       │◄──────────────────────►│  (מעקב אחר   │
        └────────┬────────┘                         │  דירות       │
                 │                                   │  שנצפו)      │
                 │                                   └──────────────┘
                 ▼
        ┌─────────────────┐
        │   Playwright     │
        │   + Stealth      │
        │  (חיקוי משתמש)   │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────┐
        │    Yad2.co.il   │
        │   (סריקת דירות) │
        └────────┬────────┘
                 │
                 │ דירות חדשות
                 ▼
        ┌─────────────────┐
        │  Telegram Bot   │
        │   (התראות)      │
        └─────────────────┘
```

---

## 🔐 אבטחה ופרטיות

### ✅ מה הבוט עושה:
- קורא מידע **ציבורי** בלבד מיד2
- שומר רק **מזהי מודעות** (לא מידע אישי)
- משתמש ב-**Secrets מוצפנים** ב-GitHub
- לא שומר סיסמאות או מידע רגיש

### ❌ מה הבוט לא עושה:
- לא נכנס לחשבון משתמש
- לא שומר פרטי משתמשים אחרים
- לא עושה CAPTCHA solving
- לא עוקף אימות דו-שלבי

### 🔒 Best Practices:
- Secrets נשמרים **רק** ב-GitHub (לא בקוד)
- `seen.json` לא מכיל מידע רגיש
- הבוט לא חושף את הטוקנים בלוגים
- Rate limiting למניעת עומס יתר

---

## 📈 ביצועים ומגבלות

### ✅ יתרונות:
- **חינם לגמרי** (GitHub Actions: 2000 דקות חינם)
- **זמינות גבוהה** (רץ 24/7)
- **עדכונים מהירים** (כל 20 דקות = 72 בדיקות ליום)
- **אמין** (error handling מקיף)

### ⚠️ מגבלות:
| מגבלה | ערך | פתרון |
|-------|-----|--------|
| GitHub Actions דקות | 2000/חודש | מספיק ל-~60 ריצות/יום |
| Telegram rate limit | 30 הודעות/שניה | הבוט מוסיף delay |
| Yad2 rate limiting | לא מתועד | Stealth + delays |
| גודל `seen.json` | ללא הגבלה | מנוקה ידנית אם נדרש |

---

## 🎨 התאמות אפשריות

### 1. שינוי תדירות סריקה
**קובץ**: `.github/workflows/main.yml`

```yaml
schedule:
  - cron: '*/10 * * * *'  # כל 10 דקות
  - cron: '0 */2 * * *'   # כל שעתיים
  - cron: '0 9,17 * * *'  # 9:00 ו-17:00 בלבד
```

### 2. הוספת פילטרים נוספים
**קובץ**: `apartment_finder.py`, שורה 89-125

אפשר להוסיף שליפה של:
- מספר חדרים
- קומה
- מ"ר
- תיאור המודעה
- תמונות

### 3. שינוי פורמט התראות
**קובץ**: `apartment_finder.py`, שורה 182-189

```python
message = (
    f"🏠 <b>דירה חדשה!</b>\n\n"
    f"💰 <b>מחיר:</b> {apt['price']}\n"
    f"📍 <b>כתובת:</b> {apt['address']}\n"
    f"📏 <b>גודל:</b> {apt.get('size', 'לא צוין')}\n"  # הוסף שדות
    f"🔗 <a href='{apt['link']}'>לצפייה במודעה</a>"
)
```

### 4. תמיכה במספר חיפושים
צור Secrets נוספים:
- `YAD2_SEARCH_URL_2`
- `YAD2_SEARCH_URL_3`

ושנה את `main()` לרוץ על כולם.

### 5. הוספת אתרים נוספים
צור מחלקה דומה ל-`Yad2Scraper`:
```python
class HomeLessScraper:
    # לוגיקה דומה
```

---

## 🧪 בדיקות

### בדיקה מקומית:
```bash
# הגדר משתני סביבה
export YAD2_SEARCH_URL="https://..."
export TELEGRAM_BOT_TOKEN="..."
export TELEGRAM_CHAT_ID="..."

# הרץ
python apartment_finder.py
```

### בדיקה ב-GitHub Actions:
1. Actions > Run workflow
2. בדוק לוגים
3. אמת הודעות ב-Telegram

### תרחישי בדיקה:
- [x] ריצה עם דירות חדשות
- [x] ריצה ללא דירות חדשות
- [x] ריצה עם URL לא תקין
- [x] ריצה עם Telegram token שגוי
- [x] ריצה עם חסימה של יד2

---

## 🐛 פתרון בעיות נפוצות

### 1. "No listings found"
**אבחון**: הסלקטורים של יד2 השתנו

**פתרון**:
```python
# עדכן את הסלקטורים בשורה 66-125
await page.wait_for_selector('.feeditem', timeout=15000)
```

### 2. "Timeout" errors
**גורמים אפשריים**:
- יד2 איטי
- GitHub Actions בעומס
- חסימה זמנית

**פתרון**: הבוט ינסה שוב בריצה הבאה (20 דקות)

### 3. Telegram לא מקבל הודעות
**בדיקות**:
1. ודא ש-Chat ID נכון
2. ודא שפתחת שיחה עם הבוט (`/start`)
3. בדוק את הלוגים ב-Actions

### 4. GitHub Actions לא רץ אוטומטית
**בדיקות**:
1. Settings > Actions > General
2. "Allow all actions" מסומן
3. ה-Repository לא מנוטרל

---

## 📚 משאבים ותיעוד

### תיעוד רשמי:
- [Playwright Docs](https://playwright.dev/python/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [GitHub Actions Docs](https://docs.github.com/en/actions)

### קבצי תיעוד בפרויקט:
1. **README.md** - סקירה כללית (עברית)
2. **SETUP_GUIDE.md** - מדריך התקנה צעד-אחר-צעד (עברית)
3. **INSTALLATION.md** - פקודות התקנה מפורטות (עברית)
4. **PROJECT_SUMMARY.md** - המסמך הזה

### קבצי קוד:
- `apartment_finder.py` - הלוגיקה המרכזית
- `.github/workflows/main.yml` - אוטומציה
- `requirements.txt` - תלויות

---

## 🚀 צעדים הבאים

### לאחר ההתקנה:
1. ✅ ודא שהבוט רץ (Actions > Run workflow)
2. ✅ בדוק שקיבלת הודעות ב-Telegram
3. ✅ עקוב אחר `seen.json` בגרסאות

### השבחות עתידיות:
- [ ] תמיכה ב-HomeLess.co.il
- [ ] תמיכה בקבוצות Facebook
- [ ] פילטרים מתקדמים (קומה, מעלית)
- [ ] שליחת תמונות בהתראות
- [ ] Dashboard עם סטטיסטיקות
- [ ] השוואת מחירים
- [ ] התראות על ירידת מחיר

---

## 💡 טיפים למשתמשים מתקדמים

### 1. ריצה על שרת פרטי
במקום GitHub Actions, אפשר להריץ ב-cron:
```bash
*/20 * * * * /path/to/venv/bin/python /path/to/apartment_finder.py
```

### 2. שימוש ב-Docker
```dockerfile
FROM python:3.11-slim
RUN apt-get update && playwright install-deps
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt && playwright install chromium
CMD ["python", "apartment_finder.py"]
```

### 3. לוגים למעקב
הוסף logging לקובץ:
```python
logging.basicConfig(
    filename='bot.log',
    level=logging.INFO
)
```

### 4. מסד נתונים במקום JSON
להחליף `seen.json` ב-SQLite:
```python
import sqlite3
conn = sqlite3.connect('apartments.db')
```

---

## 📞 תמיכה וקהילה

### דרכי תמיכה:
1. **GitHub Issues** - דווח על באגים
2. **Pull Requests** - תרומות מוזמנות
3. **Discussions** - שאלות כלליות

### קוד פתוח:
הפרויקט הזה הוא קוד פתוח ללא מגבלות שימוש.
מוזמנים לשתף, לשפר, להרחיב!

---

## 🎓 למידה נוספת

### מושגים שכדאי להכיר:
- **Web Scraping**: חילוץ מידע מאתרים
- **Headless Browser**: דפדפן ללא ממשק גרפי
- **CI/CD**: אינטגרציה ופריסה רצופה
- **Async/Await**: תכנות אסינכרוני ב-Python
- **Browser Fingerprinting**: זיהוי בוטים

### טכנולוגיות קשורות:
- **Selenium** - חלופה ל-Playwright
- **BeautifulSoup** - parsing של HTML
- **Scrapy** - framework לסריקה
- **Puppeteer** - Playwright ל-JavaScript

---

## 📊 סטטיסטיקות הפרויקט

- **שורות קוד**: ~324 (apartment_finder.py)
- **תלויות**: 3 חבילות עיקריות
- **קבצי תיעוד**: 4 מסמכים (עברית)
- **זמן פיתוח**: ~2 שעות
- **קהל יעד**: מחפשי דירות בישראל

---

## ✅ Checklist לפני השקה

- [ ] כל הקבצים הועלו ל-GitHub
- [ ] 3 Secrets הוגדרו ב-Actions
- [ ] הרצת workflow ידנית עברה בהצלחה
- [ ] קיבלת הודעת בדיקה ב-Telegram
- [ ] `seen.json` מתעדכן אוטומטית
- [ ] הבוט רץ כל 20 דקות

---

## 🎉 סיכום

יצרת בוט מקצועי שיעזור לך למצוא דירה! 

**מה הבוט יעשה בשבילך:**
- יסרוק יד2 כל 20 דקות (72 פעמים ביום)
- יודיע לך תוך דקות על דירות חדשות
- יחסוך לך שעות של בדיקות ידניות
- יפעל 24/7 בחינם לחלוטין

**בהצלחה במציאת הדירה המושלמת! 🏡**

---

**נוצר ב-16 פברואר 2026**
**גרסה: 1.0.0**
