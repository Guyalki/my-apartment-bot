# 📘 מדריך התקנה מפורט - Yad2 Apartment Finder Bot

## 🎯 סקירה כללית

מדריך זה ידריך אותך צעד אחר צעד בהקמת בוט אוטומטי למציאת דירות ביד2.

---

## 📋 מה תצטרך לפני שמתחילים

- [ ] חשבון GitHub (חינם)
- [ ] חשבון Telegram
- [ ] 15 דקות

---

## 🤖 שלב 1: יצירת בוט Telegram

### 1.1 פתח את Telegram
- פתח את אפליקציית Telegram בנייד או במחשב

### 1.2 מצא את BotFather
1. בחיפוש, חפש: `@BotFather`
2. פתח את השיחה עם BotFather (יש לו סימן אימות כחול)

### 1.3 צור בוט חדש
1. שלח: `/start`
2. שלח: `/newbot`
3. BotFather ישאל אותך לשם לבוט - לדוגמה: `My Apartment Finder`
4. לאחר מכן ישאל username - חייב להסתיים ב-`bot`, לדוגמה: `my_apartment_finder_bot`

### 1.4 שמור את הטוקן
BotFather ישלח לך הודעה עם הטוקן:
```
Use this token to access the HTTP API:
1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
```

**⚠️ חשוב מאוד: העתק את הטוקן הזה למקום בטוח!**

### 1.5 קבל את ה-Chat ID שלך
1. חפש בטלגרם: `@userinfobot`
2. פתח שיחה ושלח: `/start`
3. הבוט יחזיר לך מספר - זה ה-Chat ID שלך
4. לדוגמה: `123456789`

**⚠️ שמור גם את המספר הזה!**

### 1.6 פתח שיחה עם הבוט שלך
1. חזור ל-BotFather ולחץ על הלינק לבוט שלך
2. או חפש את ה-username שבחרת (למשל `@my_apartment_finder_bot`)
3. שלח `/start` - זה חובה כדי שהבוט יוכל לשלוח לך הודעות!

---

## 🌐 שלב 2: בניית URL חיפוש ביד2

### 2.1 גש ליד2
1. פתח דפדפן וגש ל: https://www.yad2.co.il/realestate/rent
2. (או למכירה: https://www.yad2.co.il/realestate/forsale)

### 2.2 בחר את הפרמטרים
1. בחר עיר/אזור
2. בחר מספר חדרים (למשל 3-4)
3. בחר טווח מחירים (למשל 4000-7000)
4. הוסף פילטרים נוספים אם רוצה (קומה, מעלית וכו')

### 2.3 העתק את ה-URL
1. לאחר שבחרת את כל הפרמטרים
2. העתק את כל ה-URL מסרגל הכתובות
3. ייראה בערך כך:
```
https://www.yad2.co.il/realestate/rent?city=5000&rooms=3-4&price=4000-7000
```

**⚠️ שמור גם את ה-URL הזה!**

---

## 🚀 שלב 3: העלאת הקוד ל-GitHub

### 3.1 צור Repository חדש
1. גש ל: https://github.com
2. התחבר לחשבון שלך
3. לחץ על כפתור ה-**+** למעלה מימין
4. בחר **New repository**

### 3.2 הגדר את ה-Repository
1. **Repository name**: `yad2-apartment-finder` (או כל שם אחר שתרצה)
2. **Description** (אופציונלי): "Bot for finding apartments on Yad2"
3. בחר **Public** או **Private** (שניהם יעבדו)
4. **סמן** את התיבה: "Add a README file"
5. לחץ **Create repository**

### 3.3 העלה את הקבצים

#### אופציה A: דרך הממשק של GitHub (קל יותר)

1. בעמוד ה-Repository שנוצר, לחץ על **Add file** > **Upload files**
2. גרור את כל הקבצים הבאים (או לחץ "choose your files"):
   - `apartment_finder.py`
   - `requirements.txt`
   - `seen.json`
   - `.gitignore`
   - `.env.example`

3. צור את תיקיית ה-workflow:
   - לחץ על **Add file** > **Create new file**
   - בשדה השם, הקלד: `.github/workflows/main.yml`
   - הדבק את תוכן הקובץ `main.yml`
   - לחץ **Commit changes**

#### אופציה B: דרך Git (למתקדמים)

```bash
# שכפל את הקוד שקיבלת
git clone https://github.com/YOUR_USERNAME/yad2-apartment-finder.git
cd yad2-apartment-finder

# העתק את כל הקבצים לתיקייה
# ואז:
git add .
git commit -m "Initial commit"
git push
```

---

## 🔐 שלב 4: הגדרת Secrets ב-GitHub

זה השלב החשוב ביותר! כאן תגדיר את המידע הסודי שהבוט צריך.

### 4.1 גש להגדרות
1. ב-Repository שלך, לחץ על **Settings** (למעלה)
2. בתפריט צד שמאל, לחץ על **Secrets and variables**
3. לחץ על **Actions**

### 4.2 הוסף את השלושה Secrets

#### Secret 1: YAD2_SEARCH_URL
1. לחץ **New repository secret**
2. **Name**: `YAD2_SEARCH_URL`
3. **Secret**: הדבק את ה-URL שהעתקת מיד2
4. לחץ **Add secret**

#### Secret 2: TELEGRAM_BOT_TOKEN
1. לחץ שוב **New repository secret**
2. **Name**: `TELEGRAM_BOT_TOKEN`
3. **Secret**: הדבק את הטוקן מ-BotFather
4. לחץ **Add secret**

#### Secret 3: TELEGRAM_CHAT_ID
1. לחץ שוב **New repository secret**
2. **Name**: `TELEGRAM_CHAT_ID`
3. **Secret**: הדבק את ה-Chat ID שקיבלת
4. לחץ **Add secret**

### 4.3 ודא שהכל תקין
אתה אמור לראות 3 secrets ברשימה:
- `YAD2_SEARCH_URL`
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

---

## ✅ שלב 5: הפעלת הבוט

### 5.1 הפעלה ידנית ראשונה
1. בעמוד ה-Repository, לחץ על **Actions** (למעלה)
2. בצד שמאל, תראה "Yad2 Apartment Finder"
3. לחץ על **Run workflow** > **Run workflow** (הכפתור הירוק)
4. המתן כ-30 שניות

### 5.2 בדיקת התוצאות
1. תראה ריצה חדשה ברשימה
2. לחץ עליה כדי לראות את הלוגים
3. אם הכל תקין, תראה:
   - "Starting Yad2 Apartment Finder Bot"
   - "Found X listings on page"
   - "Bot execution completed"

### 5.3 בדיקה בטלגרם
- אם יש דירות חדשות, תקבל הודעות לבוט!
- אם לא קיבלת הודעות, זה אומר שאין דירות חדשות או שראית אותן כבר

---

## 🎉 זהו! הבוט פועל!

מעכשיו הבוט ירוץ אוטומטית **כל 20 דקות** ויחפש דירות חדשות!

---

## 🔧 פתרון בעיות נפוצות

### ❌ "YAD2_SEARCH_URL environment variable not set"

**בעיה**: Secret לא הוגדר נכון

**פתרון**:
1. Settings > Secrets and variables > Actions
2. ודא שה-Name בדיוק: `YAD2_SEARCH_URL` (אותיות גדולות!)
3. מחק ותוסיף מחדש אם צריך

---

### ❌ "Telegram API error: 400"

**בעיה**: Chat ID או Token לא נכונים

**פתרון**:
1. ודא שהעתקת את הטוקן המלא מ-BotFather
2. ודא ש-Chat ID הוא מספר בלבד
3. ודא שפתחת שיחה עם הבוט ושלחת `/start`

---

### ❌ "No new apartments found" כל הזמן

**בעיה**: אין תוצאות חדשות, או ה-URL לא נכון

**פתרון**:
1. בדוק שה-URL של יד2 מחזיר תוצאות כשפותחים אותו בדפדפן
2. נסה URL עם קריטריונים רחבים יותר
3. מחק את `seen.json` ב-Repository כדי לאפס

---

### ❌ הבוט לא רץ אוטומטית

**בעיה**: GitHub Actions לא מופעל

**פתרון**:
1. Settings > Actions > General
2. ודא ש-"Allow all actions and reusable workflows" מסומן
3. ודא שה-Repository לא פרטי עם חשבון חינמי ישן

---

## 📊 ניטור והבנת הלוגים

### איך לראות לוגים:
1. Actions > לחץ על הריצה האחרונה
2. לחץ על "scrape"
3. פתח את "Run apartment finder"

### לוגים תקינים ייראו כך:
```
Starting Yad2 Apartment Finder Bot
Navigating to: https://www.yad2.co.il/...
Found 15 listings on page
New apartment found: 12345678
Sent 3 notifications
Bot execution completed
```

---

## 🎨 התאמות אישיות

### שינוי תדירות הריצה

ערוך `.github/workflows/main.yml`:

```yaml
# כל 10 דקות
- cron: '*/10 * * * *'

# כל שעה
- cron: '0 * * * *'

# כל 30 דקות
- cron: '*/30 * * * *'
```

### שינוי פורמט ההודעות בטלגרם

ערוך את הקובץ `apartment_finder.py`, שורה 182-190:

```python
message = (
    f"🏠 <b>דירה חדשה!</b>\n\n"
    f"💰 <b>מחיר:</b> {apt['price']}\n"
    # הוסף שדות נוספים כאן
)
```

---

## 🆘 קבלת עזרה

אם נתקעת:

1. **בדוק את הלוגים ב-Actions** - רוב הבעיות נראות שם
2. **ודא שכל 3 ה-Secrets מוגדרים** - זו הסיבה השכיחה ביותר
3. **פתח Issue ב-GitHub** - תאר את הבעיה והלוגים

---

## 🎓 טיפים למשתמשים מתקדמים

### ריצה מקומית לפיתוח:

```bash
# התקן תלויות
pip install -r requirements.txt
playwright install chromium

# צור קובץ .env
cp .env.example .env
# ערוך את .env עם הערכים שלך

# הרץ
python apartment_finder.py
```

### שימוש במספר חיפושים:

1. צור Secrets נוספים: `YAD2_SEARCH_URL_2`, `YAD2_SEARCH_URL_3`
2. שנה את הקוד לקרוא מספר URLs
3. הרץ מספר workflows במקביל

---

## ✨ זהו! אתה מוכן!

הבוט שלך פועל ויודיע לך על כל דירה חדשה שתעלה ליד2!

**בהצלחה במציאת הדירה המושלמת! 🏡**
