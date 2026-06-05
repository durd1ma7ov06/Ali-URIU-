#!/usr/bin/env python3
"""
Mavjud hujjatlarni yangilash + yo'q bo'lganlarni qo'shish.
URL bo'yicha tekshiradi — duplicate bo'lmaydi.
Mavjud bo'lsa UPDATE, yo'q bo'lsa INSERT.
"""
import sqlite3
from datetime import datetime, timezone

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()
now = datetime.now(timezone.utc).isoformat()

# Avval bazadagi barcha URLlarni olish
cursor.execute("SELECT url FROM documents")
existing_urls = {row[0] for row in cursor.fetchall()}
print(f"Bazada mavjud: {len(existing_urls)} ta dokument\n")

DOCS = [
    # ── Mavjud hujjatlarni yangilash (URL bir xil) ──────────────────────

    {
        "url": "https://uriu.uz/uz/rektorat/",   # ID=5, mavjud
        "title": "Rektorat — to'liq xodimlar",
        "text": """Urganch Innovatsion Universiteti Rektorat

v.v.b. REKTOR
Ismoilov Shukurulloh Habibulloh o'g'li
Ilmiy daraja: Fizika-matematika fanlari nomzodi, dotsent
Qabul kunlari: Payshanba 15:00–17:00
Telefon: +998(90)-436-20-22
Email: uriu@urgiu.uz

STRATEGIK RIVOJLANISH BO'YICHA REKTOR MASLAHATCHISI
Jumaboyev Farrux Madaminovich
Telefon: +998(90)-436-20-22
Email: uriu@urgiu.uz

O'QUV ISHLARI BO'YICHA PROREKTOR
Matnazarov Anvar Rustamovich
Ilmiy daraja: Fizika-matematika fanlar nomzodi, dotsent
Qabul kunlari: Chorshanba 10:00–12:00
Telefon: +998(90)-436-20-22
Email: MatnazarovAnvar@urgiu.uz

YOSHLAR MASALALARI VA MA'NAVIY-MA'RIFIY ISHLARI BO'YICHA PROREKTOR
Matyakubov Nurbek Rayimberganovich
Ilmiy daraja: Tarix fanlari bo'yicha falsafa doktori (PhD), dotsent
Qabul kunlari: Dushanba 10:00–17:00
Telefon: +998(91)-436-20-22
Email: MatyakubovNurbek@urgiu.uz

XALQARO HAMKORLIK ALOQALARI BO'YICHA PROREKTOR
Yusupov Davronbek Firnafasovich
Ilmiy daraja: Pedagogika fanlari bo'yicha falsafa doktori (PhD), dotsent
Qabul kunlari: Chorshanba, Juma 10:00–12:00
Telefon: +998(90)-436-20-22
Email: uriu@urgiu.uz

REKTOR MASLAHATCHISI
Matsapayev G'ayratbek Jumanyazovich
Telefon: +998(90)-436-20-22
Email: uriu@urgiu.uz
""",
    },

    {
        "url": "https://uriu.uz/uz/tsnd",   # ID=7, mavjud
        "title": "Ta'lim sifatini nazorat qilish departamenti",
        "text": """Ta'lim sifatini nazorat qilish departamenti

DEPARTAMENT BOSHLIG'I
Saidov Yuldash Razzakovich
Telefon: +998(90)-436-20-22
Email: uriu@urgiu.uz

Departament haqida:
Ta'lim sifatini nazorat qilish departamenti tashkil etishning asosiy maqsadi —
universitetda ta'lim sifatini oshirish, talaba va o'qituvchilar uchun qulay
o'qilish va o'rganish muhitini yaratish, va universitetning ta'lim jarayonini
milliy va xalqaro standartlarga mos islashini ta'minlashdir.
Departament universitetning ta'lim dasturlari, kurslar va baholash tizimlarini
muntazam tekshirib, ta'lim sifatini nazorat qilib boradi.

Maqsad va vazifalar:
- Ta'lim sifatini baholash va yoshlarga yuqori sifatli ta'lim berish
- Milliy va xalqaro ta'lim standartlariga mos bo'lish
- Talabalarning ta'lim natijalarini muntazam tahlil qilish va ularni yaxshilash
  bo'yicha tavsiyalar berish

Xodimlar:
Saidov Yuldash Razzakovich — Departament boshlig'i
San'atbekov Asadbek San'atbek o'g'li — Departament mutaxassisi
""",
    },

    {
        "url": "https://uriu.uz/uz/office_reg",   # ID=8, mavjud
        "title": "Akademik faoliyat va registrator departamenti",
        "text": """Akademik faoliyat va registrator departamenti

DEPARTAMENT BOSHLIG'I
Nafasov Izzatbek Shernafasovich
Qabul kunlari: Dushanba–Shanba 9:00–17:00
Telefon: +998(90)-436-20-22
Email: uriu@urgiu.uz

Registrator ofisida ko'rsatiladigan xizmatlar:
1. Talabalar uchun shartnoma shakllantirish
2. Elektron tizimga talabalarni kiritish va ma'lumotlarni tahrirlash
3. Fanlar katalogi to'g'risida ma'lumot berish
4. Universitet to'g'risida ma'lumot berish
5. Dars jarayonlari sifatini monitoring qilish, dars tahlillari va nazoratlar
6. Masofaviy ta'lim portali (moodle) bilan bog'liq muammolarni hal qilish
7. Birinchi kursga qabul qilingan talabalar hujjatlarini yig'ma jildini shakllantirish
8. Uzrli sabablar bilan qoldirilgan darslar uchun asoslarni qabul qilish va tizimga kiritish
9. Talabalarni fanlarga biriktirish
10. Talabalar o'qishi to'g'risidagi ma'lumotnomasi taqdim etish

Xodimlar:
Nafasov Izzatbek Shernafasovich — Departament boshlig'i
Yuldoshev Jo'shqinbek Erkaboy o'g'li — O'quv hujjatlarni yuritish
Nurjonov Xumoyun — Ta'limni kredit tizimini boshqarish bo'limi bosh mutaxassisi
""",
    },

    {
        "url": "https://uriu.uz/uz/kafedralar",   # ID=9, mavjud
        "title": "Kafedralar — to'liq ro'yxat",
        "text": """Urganch Innovatsion Universiteti Kafedralar

Universitetda 4 ta kafedra faoliyat yuritadi:

1. O'ZBEK VA XORIJIY FILOLOGIYA KAFEDRASI
   Yo'nalishlar: O'zbek tili va adabiyoti, xorijiy tillar (ingliz, rus)

2. IQTISOD VA AXBOROT TEXNOLOGIYALARI KAFEDRASI
   Yo'nalishlar: Iqtisodiyot, menejment, axborot texnologiyalari, dasturlash

3. PEDAGOGIKA VA BOSHLANG'ICH TA'LIM METODIKASI KAFEDRASI
   Yo'nalishlar: Pedagogika, boshlang'ich ta'lim, psixologiya

4. TARIX KAFEDRASI
   Yo'nalishlar: Tarix, ijtimoiy fanlar

Kafedra mudirlari haqida batafsil ma'lumot uchun:
Telefon: +998(90)-436-20-22
Email: info@uriu.uz
Manzil: Xorazm viloyati, Urganch shahri, P. Mahmud ko'chasi 59/2
""",
    },

    {
        "url": "https://uriu.uz/uz/markazlar_va_bolimlar/",   # ID=10, mavjud
        "title": "Markazlar va bo'limlar — xodimlar",
        "text": """Urganch Innovatsion Universiteti Markazlar va Bo'limlar

BO'LIMLAR VA XODIMLAR:

TALABALAR AMALIYOTI BO'LIMI
San'atbekov Asadbek San'atbek o'g'li
Lavozim: Talabalar amaliyoti bo'limi boshlig'i

SPORT KLUBI
Xudoyberganova Sharqiya Inoyat qizi
Lavozim: Urganch innovatsion universiteti sport klubi

DEVONXONA VA ARXIV
Salimova Sevara
Lavozim: Devonxona va arxiv

RAQAMLI TA'LIM TEXNOLOGIYALAR BO'LIMI
Sobirov Asadbek Umidbekovich
Lavozim: Raqamli ta'lim texnologiyalar bo'limi

AXBOROT RESURS MARKAZI (KUTUBXONA)
Sayt: https://library.uriu.uz/
Xizmatlar: Kitoblar, elektron resurslar, o'quv materiallari

Aloqa:
Telefon: +998(90)-436-20-22
Email: info@uriu.uz
""",
    },

    # ── Yangi hujjatlar (URL yo'q, qo'shiladi) ──────────────────────────

    {
        "url": "https://uriu.uz/uz/xodimlar/",   # yangi
        "title": "Barcha xodimlar to'liq ro'yxati",
        "text": """Urganch Innovatsion Universiteti — Barcha xodimlar to'liq ro'yxati

REKTORAT:
1. Ismoilov Shukurulloh Habibulloh o'g'li — v.v.b. Rektor
   (Fizika-matematika fanlari nomzodi, dotsent)
2. Jumaboyev Farrux Madaminovich — Strategik rivojlanish bo'yicha rektor maslahatchisi
3. Matnazarov Anvar Rustamovich — O'quv ishlari bo'yicha prorektor
   (Fizika-matematika fanlar nomzodi, dotsent)
4. Matyakubov Nurbek Rayimberganovich — Yoshlar masalalari bo'yicha prorektor
   (Tarix fanlari bo'yicha falsafa doktori PhD, dotsent)
5. Yusupov Davronbek Firnafasovich — Xalqaro hamkorlik bo'yicha prorektor
   (Pedagogika fanlari bo'yicha falsafa doktori PhD, dotsent)
6. Matsapayev G'ayratbek Jumanyazovich — Rektor maslahatchisi

TA'LIM SIFATINI NAZORAT QILISH DEPARTAMENTI:
7. Saidov Yuldash Razzakovich — Departament boshlig'i
8. San'atbekov Asadbek San'atbek o'g'li — Mutaxassis

AKADEMIK FAOLIYAT VA REGISTRATOR DEPARTAMENTI:
9. Nafasov Izzatbek Shernafasovich — Departament boshlig'i
10. Yuldoshev Jo'shqinbek Erkaboy o'g'li — O'quv hujjatlarni yuritish
11. Nurjonov Xumoyun — Bosh mutaxassis

BO'LIMLAR:
12. San'atbekov Asadbek San'atbek o'g'li — Talabalar amaliyoti bo'limi
13. Xudoyberganova Sharqiya Inoyat qizi — Sport klubi
14. Salimova Sevara — Devonxona va arxiv
15. Sobirov Asadbek Umidbekovich — Raqamli ta'lim texnologiyalar bo'limi

Jami: 90 nafar professor-o'qituvchi, 122 nafar xodim
Telefon: +998(90)-436-20-22
Email: info@uriu.uz
""",
    },
]

print("Natijalar:")
print("=" * 60)
updated = 0
inserted = 0

for doc in DOCS:
    url = doc['url']
    if url in existing_urls:
        cursor.execute(
            "UPDATE documents SET title=?, text=?, fetched_at=? WHERE url=?",
            (doc['title'], doc['text'], now, url)
        )
        print(f"  YANGILANDI: {doc['title']}")
        updated += 1
    else:
        cursor.execute(
            "INSERT INTO documents (url, title, text, fetched_at, status_code) VALUES (?,?,?,?,?)",
            (url, doc['title'], doc['text'], now, 200)
        )
        print(f"  QO'SHILDI:  {doc['title']}")
        inserted += 1

conn.commit()

cursor.execute("SELECT COUNT(*) FROM documents")
total = cursor.fetchone()[0]

print(f"\nYangilandi: {updated} ta")
print(f"Qo'shildi:  {inserted} ta")
print(f"Jami baza:  {total} ta dokument")
conn.close()
