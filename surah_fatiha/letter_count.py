from pathlib import Path

folder = Path(__file__).parent
file_path = folder / "quran.txt"

with open(file_path, "r", encoding="utf-8") as file:
    text = file.read()



arabic_alphabet = [
    "ا", "ب", "ت", "ث", "ج", "ح", "خ",
    "د", "ذ", "ر", "ز", "س", "ش", "ص",
    "ض", "ط", "ظ", "ع", "غ", "ف", "ق",
    "ك", "ل", "م", "ن", "ه", "و", "ي"
]


# حذف حرکات
harakat = [
    "َ", "ِ", "ُ", "ّ",
    "ْ", "ً", "ٍ", "ٌ", "ٰ"
]

clean_text = ""

for char in text:
    if char not in harakat:
        clean_text += char

# یکسان سازی شکل های الف
clean_text = clean_text.replace("أ", "ا")
clean_text = clean_text.replace("إ", "ا")
clean_text = clean_text.replace("آ", "ا")
clean_text = clean_text.replace("ٱ", "ا")


# شمارش حروف
letter_count={}
for letter in arabic_alphabet :
    letter_count[letter] = 0

for char in clean_text:

    if char.isalpha():
        if char in letter_count:
            letter_count[char] += 1
        else:
            letter_count[char] = 1


from openpyxl import Workbook

# ساخت فایل اکسل
workbook = Workbook()

# انتخاب صفحه فعال
sheet = workbook.active

# نام صفحه
sheet.title = "شمارش حروف حمد"

# عنوان ستون‌ها
sheet["A1"] = "حرف"
sheet["B1"] = "تعداد تکرار"
sheet["C1"] = "درصد فراوانی"

# محاسبه مجموع حروف
total = sum(letter_count.values())

# شروع از ردیف دوم
row = 2

# نوشتن اطلاعات در اکسل
for letter in arabic_alphabet:
    count = letter_count[letter]
    percentage = (count / total) * 100
    sheet.cell(row=row, column=1, value=letter)
    sheet.cell(row=row, column=2, value=count)
    sheet.cell(row=row, column=3, value=percentage)

    row += 1

# ثبت مجموع
sheet.cell(row=row, column=1, value="مجموع")
sheet.cell(row=row, column=2, value=total)
sheet.cell(row=row, column=3, value=100)

# ذخیره فایل
workbook.save("Fatiha_Statistics.xlsx")

print("فایل آماری ساخته شد.")


html = """
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<title>شمارش حروف سوره حمد</title>
</head>
<body>
<h2>شمارش حروف سوره حمد</h2>
<table border="1">
<tr>
<th>حرف</th>
<th>تعداد تکرار</th>
</tr>
"""

for letter, count in sorted(letter_count.items()):
    html += f"""
    <tr>
    <td>{letter}</td>
    <td>{count}</td>
    </tr>
    """

html += """
</table>
</body>
</html>
"""

with open("Fatiha_Result.html", "w", encoding="utf-8") as file:
    file.write(html)

print("فایل HTML ساخته شد.")  


    
