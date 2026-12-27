import random

maqollar = [
    ("Mehnatning tagi rohat.", "Qiyin ishdan keyin yaxshi natija keladi."),
    ("Bilim - aql chirog'i.", "Bilim to'g'ri yo'lni ko'rsatadi."),
    ("Yetti o'lchab, bir kes.", "Ishdan oldin yaxshilab o'yla."),
]
maqol, mano = random.choice(maqollar)
print(maqol)
print("Ma'nosi:", mano)
