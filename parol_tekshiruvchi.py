print("--- PAROL KUCHINI TEKSHIRUVCHI ---")
parol = input("Yangi parol kiriting: ")

uzunlik = len(parol) >= 8
raqam = any(belgi.isdigit() for belgi in parol)
katta_harf = any(belgi.isupper() for belgi in parol)

if uzunlik and raqam and katta_harf:
    print("Parolingiz juda kuchli va xavfsiz!")
else:
    print("Parol kuchsiz! Kamida 8 ta belgi, 1 ta katta harf va 1 ta raqam ishlating.")
