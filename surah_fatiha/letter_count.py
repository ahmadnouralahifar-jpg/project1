text= """
بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ
الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ
الرَّحْمَٰنِ الرَّحِيمِ
مَالِكِ يَوْمِ الدِّينِ
إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ
اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ
صِرَاطَ الَّذِينَ أَنْعَمْتَ عَلَيْهِمْ
غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ وَلَا الضَّالِّينَ
"""

harakat = [
    "َ", "ِ", "ُ", "ّ",
    "ْ", "ً", "ٍ", "ٌ", "ٰ"
]

clean_text = ""

for char in text:
    if char not in harakat:
        clean_text += char

print(clean_text)

clean_text = clean_text.replace("أ", "ا")
clean_text = clean_text.replace("إ", "ا")
clean_text = clean_text.replace("آ", "ا")
clean_text = clean_text.replace("ٱ", "ا")

letter_count = {}
for char in clean_text :
    if char.isalpha :
        if char in letter_count :
            letter_count[char] +=1

        else :
            letter_count[char] =1 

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

total = sum(letter_count.values())

print("مجموع حروف:", total)
print("تعداد حروف متمایز:", len(letter_count))

for letter, count in letter_count.items() :
    print(letter,count)

with open("result.txt", "w", encoding="utf-8") as file:
    for letter, count in letter_count.items():
        file.write(f"{letter} : {count}\n")

    
