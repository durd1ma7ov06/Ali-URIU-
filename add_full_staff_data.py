#!/usr/bin/env python3
"""
Barcha xodimlar, kafedralar, bo'limlar ma'lumotlarini bazaga qo'shish.
Rasmlardan olingan to'liq ma'lumotlar.
"""
import sqlite3
from datetime import datetime, timezone

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

now = datetime.now(timezone.utc).isoformat()

DOCS = [
    # ─────────────────────────────────────────────────────────────────────
    # REKTORAT — TO'LIQ
    # ─────────────────────────────────────────────────────────────────────
    {
        "url": "https://uriu.uz/uz/rektorat/toliq/",
        "title": "Rektorat — to'liq xodimlar ro'yxati",
        "text": """Urganch Innovatsion Universiteti Rektorat xodimlari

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

    # ─────────────────────────────────────────────────────────────────────
    # TA'LIM SIFATINI NAZORAT QILISH DEPARTAMENTI
    # ─────────────────────────────────────────────────────────────────────
    {
        "url": "https://uriu.uz/uz/tsnd/toliq/",
        "title": "Ta'lim sifatini nazorat qilish departamenti — xodimlar",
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

Maqsad va vazifalar:
- Ta'lim sifatini baholash va yoshlarga yuqori sifatli ta'lim berish
- Milliy va xalqaro ta'lim standartlariga mos bo'lish
- Talabalarning ta'lim natijalarini muntazam tahlil qilish va ularni yaxshilash
  bo'yicha tavsiyalar berish

Xodimlar:
Saidov Yuldash Razzakovich — Departament boshlig'i
San'atbekov Asadbek San'atbek o'g'li — Ta'lim sifatini nazorat qilish
  departamenti mutaxassisi
""",
    },

    # ─────────────────────────────────────────────────────────────────────
    # AKADEMIK FAOLIYAT VA REGISTRATOR DEPARTAMENTI
    # ─────────────────────────────────────────────────────────────────────
    {
        "url": "https://uriu.uz/uz/office_reg/toliq/",
        "title": "Akademik faoliyat va registrator departamenti — xodimlar",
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

    # ─────────────────────────────────────────────────────────────────────
    # KAFEDRALAR — TO'LIQ
    # ─────────────────────────────────────────────────────────────────────
    {
        "url": "https://uriu.uz/uz/kafedralar/toliq/",
        "title": "Kafedralar — to'liq ro'yxat va mudirlar",
        "text": """Urganch Innovatsion Universiteti Kafedralar

Universitetda 4 ta kafedra faoliyat yuritadi:

1. O'ZBEK VA XORIJIY FILOLOGIYA KAFEDRASI
   (O'zbek tili va adabiyoti, xorijiy tillar)

2. IQTISOD VA AXBOROT TEXNOLOGIYALARI KAFEDRASI
   (Iqtisodiyot, menejment, IT, dasturlash)

3. PEDAGOGIKA VA BOSHLANG'ICH TA'LIM METODIKASI KAFEDRASI
   (Pedagogika, boshlang'ich ta'lim, psixologiya)

4. TARIX KAFEDRASI
   (Tarix, ijtimoiy fanlar)

Kafedralar haqida batafsil ma'lumot uchun:
Telefon: +998(90)-436-20-22
Email: info@uriu.uz
Manzil: Xorazm viloyati, Urganch shahri, P. Mahmud ko'chasi 59/2
""",
    },

    # ─────────────────────────────────────────────────────────────────────
    # MARKAZLAR VA BO'LIMLAR — TO'LIQ XODIMLAR
    # ─────────────────────────────────────────────────────────────────────
    {
        "url": "https://uriu.uz/uz/markazlar_va_bolimlar/toliq/",
        "title": "Markazlar va bo'limlar — to'liq xodimlar ro'yxati",
        "text": """Urganch Innovatsion Universiteti Markazlar va Bo'limlar

BO'LIMLAR:

TALABALAR AMALIYOTI BO'LIMI
San'atbekov Asadbek San'atbek o'g'li
Lavozim: Talabalar amaliyoti bo'limi

SPORT KLUBI
Xudoyberganova Sharqiya Inoyat qizi
Lavozim: Urganch innovatsion universiteti sport klubi

DEVONXONA VA ARXIV
Salimova Sevara
Lavozim: Devonxona va arxiv

RAQAMLI TA'LIM TEXNOLOGIYALAR BO'LIMI
Sobirov Asadbek Umidbekovich
Lavozim: Raqamli ta'lim texnologiyalar bo'limi

MARKAZLAR:

AXBOROT RESURS MARKAZI (KUTUBXONA)
Manzil: https://library.uriu.uz/
Xizmatlar: Kitoblar, elektron resurslar, o'quv materiallari

Aloqa:
Telefon: +998(90)-436-20-22
Email: info@uriu.uz
""",
    },

    # ─────────────────────────────────────────────────────────────────────
    # BARCHA XODIMLAR UMUMIY RO'YXATI
    # ─────────────────────────────────────────────────────────────────────
    {
        "url": "https://uriu.uz/uz/xodimlar/barchasi/",
        "title": "Barcha xodimlar ro'yxati",
        "text": """Urganch Innovatsion Universiteti — Barcha xodimlar

REKTORAT:
- Ismoilov Shukurulloh Habibulloh o'g'li — v.v.b. Rektor
- Jumaboyev Farrux Madaminovich — Strategik rivojlanish bo'yicha rektor maslahatchisi
- Matnazarov Anvar Rustamovich — O'quv ishlari bo'yicha prorektor
- Matyakubov Nurbek Rayimberganovich — Yoshlar masalalari bo'yicha prorektor
- Yusupov Davronbek Firnafasovich — Xalqaro hamkorlik bo'yicha prorektor
- Matsapayev G'ayratbek Jumanyazovich — Rektor maslahatchisi

TA'LIM SIFATINI NAZORAT QILISH DEPARTAMENTI:
- Saidov Yuldash Razzakovich — Departament boshlig'i
- San'atbekov Asadbek San'atbek o'g'li — Mutaxassis

AKADEMIK FAOLIYAT VA REGISTRATOR DEPARTAMENTI:
- Nafasov Izzatbek Shernafasovich — Departament boshlig'i
- Yuldoshev Jo'shqinbek Erkaboy o'g'li — O'quv hujjatlarni yuritish
- Nurjonov Xumoyun — Bosh mutaxassis

BO'LIMLAR:
- San'atbekov Asadbek San'atbek o'g'li — Talabalar amaliyoti bo'limi
- Xudoyberganova Sharqiya Inoyat qizi — Sport klubi
- Salimova Sevara — Devonxona va arxiv
- Sobirov Asadbek Umidbekovich — Raqamli ta'lim texnologiyalar bo'limi

Jami: 90 nafar professor-o'qituvchi, 122 nafar xodim
Telefon: +998(90)-436-20-22
Email: info@uriu.uz
""",
    },
]

print("Bazaga ma'lumotlar qo'shilmoqda...")
print("=" * 60)

for doc in DOCS:
    cursor.execute("SELECT id FROM documents WHERE url = ?", (doc['url'],))
    existing = cursor.fetchone()
    if existing:
        cursor.execute(
            "UPDATE documents SET title=?, text=?, fetched_at=? WHERE url=?",
            (doc['title'], doc['text'], now, doc['url'])
        )
        print(f"YANGILANDI: {doc['title']}")
    else:
        cursor.execute(
            "INSERT INTO documents (url, title, text, fetched_at, status_code) VALUES (?,?,?,?,?)",
            (doc['url'], doc['title'], doc['text'], now, 200)
        )
        print(f"QO'SHILDI:  {doc['title']}")

conn.commit()

# Jami hisob
cursor.execute("SELECT COUNT(*) FROM documents")
total = cursor.fetchone()[0]
print(f"\nJami dokumentlar: {total}")

conn.close()
print("\nBaza yangilandi! Endi indeksni qayta quramiz...")
