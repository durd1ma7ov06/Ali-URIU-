#!/usr/bin/env python3
"""Final comprehensive test"""

from knowledge_qa import answer_university_question

tests = [
    ("1. Ismi", "sening isming nima"),
    ("2. Universitet haqida", "universitet haqida ma'lumot ber"),
    ("3. Yo'nalishlar", "universitetda qanday yo'nalishlar bor"),
    ("4. Talabalar soni", "nechta talaba bor"),
    ("5. Rektor", "rektor kim"),
    ("6. Prorektorlar", "prorektorlar kimlar"),
    ("7. Joylashuv", "universitet qayerda joylashgan"),
    ("8. Imkoniyatlar", "universitetda qanday imkoniyatlar bor"),
    ("9. Aloqa", "universitet bilan qanday bog'lanish mumkin"),
    ("10. Tashkil etilgan", "universitet qachon tashkil etilgan"),
    ("11. Kafedralar", "kafedralar haqida ma'lumot ber"),
]

print("\n" + "=" * 80)
print("YAKUNIY TEST")
print("=" * 80 + "\n")

success = 0
total = len(tests)

for name, question in tests:
    result = answer_university_question(question, top_k=10)
    status = "OK" if result['answered'] else "FAIL"
    print(f"{status:4} | {name:25} | {question}")
    if result['answered']:
        success += 1
        answer = result['answer'][:80] + "..." if len(result['answer']) > 80 else result['answer']
        print(f"     | Javob: {answer}")
    print()

print("=" * 80)
print(f"NATIJA: {success}/{total} ({success/total*100:.1f}%)")
print("=" * 80)
