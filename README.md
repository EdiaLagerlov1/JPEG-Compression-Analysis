# JPEG Compression Analysis

ניתוח הקשר בין רמת איכות דחיסת JPEG (Q) לבין גודל הקובץ ורמת השגיאה.

## תיאור

כלי זה מאפשר לבחון כיצד פרמטר האיכות (Quality Factor) של פורמט JPEG משפיע על:
- **גודל הקובץ** - כמה מקום התמונה הדחוסה תופסת
- **רמת השגיאה** - כמה איכות אבדה בתהליך הדחיסה (MSE)

## מבנה הפרויקט

```
.
├── src/
│   ├── main.py              # נקודת כניסה ראשית
│   ├── config.py            # הגדרות והפרמטרים
│   ├── compressor.py        # דחיסת JPEG
│   ├── error_calculator.py  # חישוב MSE
│   ├── visualizer.py        # יצירת גרפים
│   └── results_manager.py   # ניהול תוצאות
├── input/                   # תמונות מקור
├── output/                  # תוצאות (נוצר אוטומטית)
├── requirements.txt         # תלויות Python
└── README.md
```

## התקנה

### שיטה 1: עם uv (מומלץ - מהיר וחכם)

[uv](https://github.com/astral-sh/uv) הוא מנהל חבילות מודרני ומהיר ל-Python.

```bash
# התקן uv (אם עדיין לא מותקן)
curl -LsSf https://astral.sh/uv/install.sh | sh

# צור סביבה וירטואלית והתקן תלויות (פקודה אחת!)
uv sync

# הפעל את הניתוח
uv run python src/main.py
```

### שיטה 2: עם pip קלאסי

```bash
# צור סביבת Python וירטואלית
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# או
venv\Scripts\activate  # Windows

# התקן תלויות
pip install -r requirements.txt
```

## שימוש

### שימוש בסיסי

1. שים תמונה בתיקיית `input/` (למשל: `input/photo.jpg`)

2. הרץ את הניתוח:

**עם uv:**
```bash
uv run python src/main.py
```

**עם pip:**
```bash
cd src
python main.py
```

### הגדרה מותאמת אישית

ניתן להגדיר את הפרמטרים באמצעות משתני סביבה:

```bash
# נתיב לתמונה
export JPEG_IMAGE_PATH="input/my_photo.jpg"

# תיקיית פלט
export JPEG_OUTPUT_DIR="output_custom"

# רמות איכות לבדיקה (ערכים מופרדים בפסיקים)
export JPEG_QUALITY_LEVELS="5,15,25,40,60,80,95"

# הרץ
cd src
python main.py
```

### דוגמה מלאה

```bash
# הורד תמונת דוגמה
mkdir -p input
curl -o input/sample.jpg https://picsum.photos/1920/1080

# הרץ ניתוח (בחר אחד)
uv run python src/main.py  # עם uv
# או
cd src && python main.py   # עם pip
```

## תוצאות

הכלי יוצר בתיקיית `output/`:

### קבצים
- `results.csv` - טבלת תוצאות מפורטת
- `quality_vs_metrics.png` - גרף Q vs גודל/MSE
- `histogram_Q*.png` - היסטוגרמות שגיאה לכל רמת Q
- `*_Q*.jpg` - תמונות דחוסות

### טבלת תוצאות (דוגמה)

```
    Q |  Size (KB) |        MSE | Compression %
------+------------+------------+--------------
   10 |      45.23 |     256.45 |        95.68%
   30 |     123.67 |      89.32 |        88.22%
   50 |     234.12 |      42.18 |        77.69%
   70 |     412.34 |      18.76 |        60.72%
   90 |     823.45 |       6.23 |        21.56%
```

## מדדי איכות

### MSE (Mean Squared Error)
- ממוצע ריבוע השגיאות בין התמונה המקורית לדחוסה
- **ערך נמוך יותר = איכות טובה יותר**
- נע בין 0 (זהה למקור) ל-∞
- נוסחה: `MSE = (1/n) × Σ(original - compressed)²`

### יחס דחיסה (Compression Ratio)
- אחוז ההקטנה בגודל הקובץ
- דוגמה: 85% = הקובץ קטן ב-85% מהמקור

## המלצות לפי שימוש

| שימוש | Q מומלץ | MSE טיפוסי | הערות |
|-------|---------|-----------|-------|
| מסמכים סרוקים | 60-70 | ~10-20 | טקסט חייב להיות ברור |
| תמונות לאינטרנט | 75-85 | ~5-10 | איזון טוב בין איכות למהירות |
| גלריות/תיקי עבודות | 85-95 | ~1-5 | איכות גבוהה |
| ארכיון מקצועי | 95-100 | <1 | שמירה מרבית של פרטים |

## מבנה הקוד

הפרויקט בנוי לפי עקרונות:
- **150 שורות מקסימום לקובץ** - קריאות ותחזוקה
- **Single Responsibility** - כל מודול עושה דבר אחד
- **אין קוד כפול** - לוגיקה משותפת מופשטת לפונקציות

### מודולים

- `config.py` (95 שורות) - ניהול הגדרות
- `compressor.py` (105 שורות) - דחיסת תמונות
- `error_calculator.py` (97 שורות) - חישובי שגיאה
- `visualizer.py` (126 שורות) - ויזואליזציה
- `results_manager.py` (122 שורות) - ניהול תוצאות
- `main.py` (142 שורות) - תזרים ראשי

## פתרון בעיות

### "Image not found"
וודא שהתמונה קיימת בנתיב שציינת:
```bash
ls -lh input/
```

### "Module not found"
התקן מחדש את התלויות:
```bash
uv sync  # עם uv
# או
pip install -r requirements.txt  # עם pip
```

### התמונות נראות זהות
נסה טווח רחב יותר של Q:
```bash
export JPEG_QUALITY_LEVELS="5,10,20,40,60,80,95"
```

### שגיאות זיכרון עם תמונות גדולות
הקטן את התמונה המקורית:
```python
from PIL import Image
img = Image.open("large.jpg")
img.thumbnail((2000, 2000))
img.save("input/resized.jpg")
```

## הרחבות אפשריות

- תמיכה בפורמטים נוספים (WebP, AVIF)
- מדדי איכות נוספים (SSIM, VMAF)
- ממשק גרפי
- ניתוח batch של מספר תמונות
- השוואה בין אלגוריתמי דחיסה שונים

## רישיון

פרויקט חינוכי ללא רישיון ספציפי.
