# أتمتة البيانات باستخدام Python

مشروع تطبيقي يعرض استخدام Python في تنظيف ملفات CSV وفحص جودة البيانات وإعداد ملخصات بسيطة. الأمثلة تعليمية ولا تحتوي على بيانات حقيقية أو خاصة.

## ما يغطيه المشروع

- قراءة ملفات CSV باستخدام مكتبة Python القياسية
- إزالة المسافات الزائدة من أسماء الأعمدة والقيم
- عدّ الصفوف والقيم المفقودة
- حفظ نسخة منظفة من الملف
- إعداد ملخص سريع لجودة البيانات

## مثال: تنظيف ملف CSV وفحصه

```python
import csv
from collections import Counter

INPUT_FILE = "data.csv"
OUTPUT_FILE = "data_clean.csv"

with open(INPUT_FILE, newline="", encoding="utf-8-sig") as source:
    reader = csv.DictReader(source)
    fieldnames = [name.strip() for name in (reader.fieldnames or [])]
    rows = []
    missing = Counter()

    for raw_row in reader:
        row = {
            key.strip(): (value.strip() if isinstance(value, str) else value)
            for key, value in raw_row.items()
            if key is not None
        }
        rows.append(row)
        for field in fieldnames:
            if not row.get(field):
                missing[field] += 1

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as target:
    writer = csv.DictWriter(target, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Rows: {len(rows)}")
print(f"Columns: {len(fieldnames)}")
print("Missing values:", dict(missing))
```

## طريقة الاستخدام

1. ضع ملفًا باسم `data.csv` بجانب السكربت.
2. شغّل السكربت باستخدام Python 3.
3. راجع الملف الناتج `data_clean.csv` وملخص القيم المفقودة.
