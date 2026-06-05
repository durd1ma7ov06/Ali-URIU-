#!/usr/bin/env python3
import sys, os
os.environ["PYTHONIOENCODING"] = "utf-8"
from knowledge_qa import answer_university_question

tests = [
    # Rektorat
    ("Rektor",                    "rektor kim"),
    ("Prorektorlar",              "prorektorlar kimlar"),
    ("O'quv prorektori",          "o'quv ishlari bo'yicha prorektor kim"),
    ("Yoshlar prorektori",        "yoshlar masalalari bo'yicha prorektor kim"),
    ("Xalqaro prorektor",         "xalqaro hamkorlik bo'yicha prorektor kim"),
    ("Rektor maslahatchisi",      "rektor maslahatchisi kim"),
    # Ta'lim sifati departamenti
    ("TSND boshlig'i",            "ta'lim sifatini nazorat qilish departamenti boshlig'i kim"),
    ("TSND xodimlari",            "ta'lim sifati departamenti xodimlari"),
    # Akademik faoliyat
    ("Akademik boshlig'i",        "akademik faoliyat departamenti boshlig'i kim"),
    ("Akademik xodimlari",        "registrator departamenti xodimlari"),
    # Kafedralar
    ("Kafedralar ro'yxati",       "kafedralar haqida ma'lumot ber"),
    ("Kafedra mudirlari",         "kafedra mudirlari kimlar"),
    # Markazlar va bo'limlar
    ("Markazlar",                 "universitetda qanday markazlar va bo'limlar bor"),
    ("Sport klubi",               "sport klubi rahbari kim"),
    ("Raqamli ta'lim",            "raqamli ta'lim bo'limi xodimi kim"),
    ("Ma'naviyat bo'limi",        "ma'naviyat bo'limi xodimi kim"),
    ("Devonxona",                 "devonxona va arxiv xodimi kim"),
    ("Axborot markazi",           "axborot resurs markazi xodimi kim"),
    # Statistika
    ("Talabalar soni",            "nechta talaba bor"),
    ("O'qituvchilar soni",        "nechta o'qituvchi ishlaydi"),
    ("Xodimlar soni",             "xodimlar soni qancha"),
    # Moliya
    ("Grant",                     "grant bormi universitetda"),
    ("Kontrakt",                  "kontrakt to'lovi haqida"),
    ("Stipendiya",                "stipendiya bormi"),
    # Qabul
    ("Qabul hujjatlari",          "qabul uchun qanday hujjatlar kerak"),
    # Aloqa
    ("Manzil",                    "universitet manzili"),
    ("Telefon",                   "telefon raqami"),
]

print("\n" + "=" * 72)
print("TO'LIQ XODIMLAR VA TUZILMA TESTI")
print("=" * 72 + "\n")

ok = fail = 0
fails = []

for name, q in tests:
    r = answer_university_question(q, top_k=10)
    if r['answered']:
        ok += 1
        ans = r['answer'][:65] + "..." if len(r['answer']) > 65 else r['answer']
        print(f"OK   {name:28} -> {ans}")
    else:
        fail += 1
        fails.append((name, q, r.get('reason','')))
        print(f"FAIL {name:28} -> [{r.get('reason','')}]")

print("\n" + "=" * 72)
print(f"NATIJA: {ok}/{len(tests)} ({ok/len(tests)*100:.0f}%)")
if fails:
    print(f"\nMuvaffaqiyatsiz ({fail} ta):")
    for n, q, r in fails:
        print(f"  - {n}: '{q}'")
print("=" * 72)
