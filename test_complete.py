#!/usr/bin/env python3
"""To'liq test - barcha muhim savollar"""
import sys, os
os.environ["PYTHONIOENCODING"] = "utf-8"

from knowledge_qa import answer_university_question

tests = [
    # Asosiy savollar
    ("1.  Ismi",              "sening isming nima"),
    ("2.  Universitet",       "universitet haqida ma'lumot ber"),
    ("3.  Yo'nalishlar",      "universitetda qanday yo'nalishlar bor"),
    ("4.  Bakalavriat",       "bakalavriat yo'nalishlari"),
    ("5.  Magistratura",      "magistratura mutaxassisliklari"),
    # Statistika
    ("6.  Talabalar soni",    "nechta talaba bor"),
    ("7.  O'qituvchilar",     "nechta o'qituvchi ishlaydi"),
    ("8.  Xodimlar soni",     "xodimlar soni qancha"),
    # Rahbariyat
    ("9.  Rektor",            "rektor kim"),
    ("10. Prorektorlar",      "prorektorlar kimlar"),
    # Moliya
    ("11. Grant",             "grant bormi universitetda"),
    ("12. Kontrakt",          "kontrakt to'lovi qancha"),
    ("13. Stipendiya",        "stipendiya bormi"),
    # Qabul
    ("14. Qabul",             "qabul haqida ma'lumot"),
    ("15. Hujjatlar",         "qabul uchun qanday hujjatlar kerak"),
    # Joylashuv va aloqa
    ("16. Manzil",            "universitet qayerda joylashgan"),
    ("17. Telefon",           "telefon raqami nima"),
    ("18. Email",             "email manzili nima"),
    # Tuzilma
    ("19. Kafedralar",        "kafedralar haqida ma'lumot ber"),
    ("20. Markazlar",         "universitetda qanday markazlar bor"),
    # Qo'shimcha
    ("21. Tashkil etilgan",   "universitet qachon tashkil etilgan"),
    ("22. Litsenziya",        "litsenziya raqami nima"),
    ("23. Imkoniyatlar",      "universitetda qanday imkoniyatlar bor"),
    ("24. Aloqa",             "universitet bilan qanday bog'lanish mumkin"),
]

print("\n" + "=" * 70)
print("TO'LIQ TEST — BARCHA MUHIM SAVOLLAR")
print("=" * 70 + "\n")

ok = 0
fail = 0
fail_list = []

for name, question in tests:
    result = answer_university_question(question, top_k=10)
    if result['answered']:
        ok += 1
        ans = result['answer']
        short = ans[:70] + "..." if len(ans) > 70 else ans
        print(f"OK   {name:25} -> {short}")
    else:
        fail += 1
        fail_list.append((name, question, result.get('reason','')))
        print(f"FAIL {name:25} -> [{result.get('reason','')}]")

print("\n" + "=" * 70)
print(f"NATIJA: {ok}/{len(tests)} ({ok/len(tests)*100:.0f}%)")
if fail_list:
    print(f"\nMuvaffaqiyatsiz ({fail} ta):")
    for name, q, reason in fail_list:
        print(f"  - {name}: '{q}' [{reason}]")
print("=" * 70)
