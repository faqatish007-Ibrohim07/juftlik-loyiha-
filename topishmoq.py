topishmoqlar = [
    ("Qat-qat qatlama, aqling bo'lsa tashlama. U nima?", "kitob"),
    ("O'zi kichkina, lekin butun dunyoni sig'diradi. U nima?", "ko'z"),
    ("Tunda ko'rinadi, kunduzi yo'qoladi. U nima?", "yulduz")
]

togri = 0
print("--- TOPISHMOQLAR O'YINI ---")

for savol, javob in topishmoqlar:
    taxmin = input(f"\n{savol}\nJavobingiz: ").strip().lower()
    if taxmin == javob:
        print("To'g'ri topdingiz!")
        togri += 1
    else:
        print(f"Xato! To'g'ri javob: {javob}")

print(f"\nNatija: {len(topishmoqlar)} tadan {togri} tasini topdingiz!")
