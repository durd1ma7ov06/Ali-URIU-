#!/usr/bin/env python3
"""
Barcha muhim savollarni test qilish
Test all important questions about the university
"""

from knowledge_qa import answer_university_question

def test_query(number, question, expected_info=""):
    print("=" * 80)
    print(f"{number}. SAVOL: {question}")
    if expected_info:
        print(f"   Kutilgan ma'lumot: {expected_info}")
    print("=" * 80)
    
    result = answer_university_question(question, top_k=10)
    
    if result['answered']:
        print(f"✅ JAVOB TOPILDI")
        print(f"\n{result['answer']}")
        print(f"\nEngine: {result['engine']}")
        if result['sources']:
            print(f"\nManbalar:")
            for source in result['sources'][:3]:
                print(f"  - {source['title']} (score: {source['score']})")
    else:
        print(f"❌ JAVOB TOPILMADI")
        print(f"Sabab: {result['reason']}")
        if result['sources']:
            print(f"\nQidirilgan manbalar:")
            for source in result['sources'][:3]:
                print(f"  - {source['title']} (score: {source['score']})")
    
    print()
    return result['answered']

def main():
    print("\n" + "=" * 80)
    print("UNIVERSITET HAQIDA BARCHA MUHIM SAVOLLAR TESTI")
    print("=" * 80)
    print()
    
    results = []
    
    # 1. O'zi haqida / ismi
    results.append(test_query(
        1,
        "sening isming nima",
        "Ali, Urganch Innovatsion Universiteti yordamchisi"
    ))
    
    # 2. Universitet haqida umumiy ma'lumot
    results.append(test_query(
        2,
        "universitet haqida ma'lumot ber",
        "Universitet tarixi, maqsadi, yo'nalishlari"
    ))
    
    # 3. Yo'nalishlar
    results.append(test_query(
        3,
        "universitetda qanday yo'nalishlar bor",
        "Bakalavriat va magistratura yo'nalishlari"
    ))
    
    # 4. Statistika / talabalar soni
    results.append(test_query(
        4,
        "universitetda nechta talaba o'qiydi",
        "Talabalar soni"
    ))
    
    # 5. Rektor va rahbariyat
    results.append(test_query(
        5,
        "rektor kim",
        "Ismoilov Shukurulloh Habibulloh o'g'li"
    ))
    
    results.append(test_query(
        "5a",
        "prorektorlar kimlar",
        "Barcha prorektorlar ro'yxati"
    ))
    
    # 6. Joylashuv / manzil
    results.append(test_query(
        6,
        "universitet qayerda joylashgan",
        "Manzil va joylashuv"
    ))
    
    # 7. Talabalar soni (boshqa so'rov)
    results.append(test_query(
        7,
        "nechta talaba bor",
        "Talabalar soni"
    ))
    
    # 8. O'qituvchilar soni
    results.append(test_query(
        8,
        "nechta o'qituvchi ishlaydi",
        "O'qituvchilar soni"
    ))
    
    # 9. Imkoniyatlar
    results.append(test_query(
        9,
        "universitetda qanday imkoniyatlar bor",
        "Ta'lim imkoniyatlari, markazlar, kutubxona"
    ))
    
    # 10. Aloqa / kontakt
    results.append(test_query(
        10,
        "universitet bilan qanday bog'lanish mumkin",
        "Telefon, email, manzil"
    ))
    
    # Qo'shimcha muhim savollar
    results.append(test_query(
        11,
        "universitet qachon tashkil etilgan",
        "2022-yil"
    ))
    
    results.append(test_query(
        12,
        "kafedralar haqida ma'lumot ber",
        "Kafedralar ro'yxati"
    ))
    
    results.append(test_query(
        13,
        "qabul haqida ma'lumot",
        "Qabul jarayoni"
    ))
    
    # Natijalar
    print("=" * 80)
    print("TEST NATIJALARI")
    print("=" * 80)
    total = len(results)
    success = sum(results)
    print(f"Jami savollar: {total}")
    print(f"Muvaffaqiyatli: {success}")
    print(f"Muvaffaqiyatsiz: {total - success}")
    print(f"Foiz: {success/total*100:.1f}%")
    print("=" * 80)

if __name__ == "__main__":
    main()
