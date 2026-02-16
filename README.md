# 🏠 Yad2 Apartment Finder Bot

בוט Python אוטומטי למציאת דירות ביד2 עם התראות ל-Telegram. רץ אוטומטית כל 20 דקות ב-GitHub Actions.

## ✨ תכונות

- 🔍 סריקה אוטומטית של מודעות דירות ביד2
- 🛡️ עמידות לחסימות עם Playwright Stealth
- 📱 התראות Telegram על דירות חדשות
- 💾 מעקב אחר דירות שכבר נצפו (למניעת התראות כפולות)
- ⚡ ריצה אוטומטית כל 20 דקות ב-GitHub Actions
- 🌐 מחקה התנהגות משתמש אמיתי

## 📋 דרישות מקדימות

1. חשבון GitHub
2. בוט Telegram (יצירה דרך [@BotFather](https://t.me/botfather))
3. Chat ID של Telegram (קבלה דרך [@userinfobot](https://t.me/userinfobot))

## 🚀 הקמה

### שלב 1: יצירת בוט Telegram

1. פתח שיחה עם [@BotFather](https://t.me/botfather) ב-Telegram
2. שלח `/newbot` וצור בוט חדש
3. שמור את ה-**Bot Token** שתקבל
4. פתח שיחה עם [@userinfobot](https://t.me/userinfobot)
5. שמור את ה-**Chat ID** שלך

### שלב 2: העלאה ל-GitHub

1. צור repository חדש ב-GitHub
2. העלה את כל הקבצים:
   - `apartment_finder.py`
   - `requirements.txt`
   - `seen.json`
   - `.github/workflows/main.yml`

### שלב 3: הגדרת Secrets ב-GitHub

עבור ל-Settings > Secrets and variables > Actions > New repository secret והוסף:

1. **YAD2_SEARCH_URL**
   - ערך: URL של חיפוש ביד2 (לדוגמה: `https://www.yad2.co.il/realestate/rent?city=5000&rooms=3-4&price=4000-7000`)
   
2. **TELEGRAM_BOT_TOKEN**
   - ערך: הטוקן שקיבלת מ-BotFather
   
3. **TELEGRAM_CHAT_ID**
   - ערך: ה-Chat ID שלך

### שלב 4: הפעלה

הבוט יתחיל לרוץ אוטומטית כל 20 דקות!

אפשר גם להריץ ידנית:
- Actions > Yad2 Apartment Finder > Run workflow

## 📁 מבנה הפרויקט

```
apartment-finder/
├── apartment_finder.py      # הסקריפט הראשי
├── requirements.txt          # תלויות Python
├── seen.json                 # מעקב אחר דירות שנצפו
├── .github/
│   └── workflows/
│       └── main.yml         # הגדרות GitHub Actions
└── README.md                 # תיעוד
```

## 🔧 איך זה עובד

1. **סריקה**: הבוט מבקר בעמוד החיפוש ביד2 עם Playwright
2. **עקיפת חסימות**: משתמש ב-playwright-stealth כדי להיראות כמו משתמש אמיתי
3. **שליפת נתונים**: מחלץ מזהה, מחיר, כתובת ולינק
4. **סינון**: משווה מול `seen.json` כדי למצוא רק דירות חדשות
5. **התראה**: שולח הודעה ל-Telegram עם פרטי הדירה
6. **שמירה**: מעדכן את `seen.json` עם המזהים החדשים

## 🛠️ התקנה מקומית (אופציונלי)

```bash
# התקן תלויות
pip install -r requirements.txt

# התקן דפדפנים של Playwright
playwright install chromium

# הגדר משתני סביבה
export YAD2_SEARCH_URL="https://www.yad2.co.il/realestate/rent?city=5000"
export TELEGRAM_BOT_TOKEN="your_bot_token"
export TELEGRAM_CHAT_ID="your_chat_id"

# הרץ
python apartment_finder.py
```

## 🎯 טיפים לשימוש

### בניית URL חיפוש

1. גש ל-[Yad2](https://www.yad2.co.il/realestate/rent)
2. בחר את הפרמטרים שלך (עיר, חדרים, מחיר וכו')
3. העתק את ה-URL המלא מהדפדפן
4. שים אותו ב-Secret `YAD2_SEARCH_URL`

### דוגמאות URL

```
# דירות להשכרה בתל אביב, 3-4 חדרים, 4000-7000 ₪
https://www.yad2.co.il/realestate/rent?city=5000&rooms=3-4&price=4000-7000

# דירות למכירה בחיפה, 4+ חדרים
https://www.yad2.co.il/realestate/forsale?city=6200&rooms=4-5

# דירות להשכרה בירושלים, עד 5000 ₪
https://www.yad2.co.il/realestate/rent?city=3000&price=-5000
```

## 🐛 פתרון בעיות

### הבוט לא שולח הודעות

1. בדוק שה-Secrets מוגדרים נכון
2. ודא שפתחת שיחה עם הבוט ב-Telegram (שלח `/start`)
3. בדוק את ה-Actions logs ב-GitHub

### "No new apartments found" כל הזמן

1. נסה URL חיפוש שונה עם יותר תוצאות
2. מחק את `seen.json` כדי לאפס את המעקב

### שגיאות Playwright

GitHub Actions מטפל בכך אוטומטית, אבל אם אתה רץ מקומית:
```bash
playwright install-deps
```

## ⚙️ התאמה אישית

### שינוי תדירות הריצה

ערוך את `.github/workflows/main.yml`:

```yaml
schedule:
  - cron: '*/20 * * * *'  # כל 20 דקות
  - cron: '*/10 * * * *'  # כל 10 דקות
  - cron: '0 * * * *'     # כל שעה
```

### שינוי פורמט ההודעות

ערוך את הפונקציה `notify_apartments` ב-`apartment_finder.py`

## 📊 מגבלות

- GitHub Actions: 2000 דקות חינם לחודש (מספיק ל-60+ ריצות ליום)
- Telegram: 30 הודעות לשנייה לבוט
- Yad2: עשוי לחסום אם יש יותר מדי בקשות (הבוט מטפל בזה)

## 🔒 אבטחה

- כל הסודות מאוחסנים כ-GitHub Secrets (מוצפנים)
- הקוד לא שומר סיסמאות או מידע רגיש
- הבוט רק קורא מידע ציבורי מיד2

## 📝 רישיון

פרויקט חינמי לשימוש אישי. השתמש באחריות שלך.

## 💡 רעיונות להרחבה

- [ ] תמיכה באתרים נוספים (HomeLess, Facebook)
- [ ] פילטרים מתקדמים (קומה, מרוהט, חיות)
- [ ] תמונות בהתראות Telegram
- [ ] השוואת מחירים היסטוריים
- [ ] Dashboard עם סטטיסטיקות

## 🤝 תרומה

מוזמנים לפתוח Issues או Pull Requests!

---

**הצלחה במציאת הדירה המושלמת! 🏡**
