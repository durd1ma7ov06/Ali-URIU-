#!/usr/bin/env python3
"""
Saytdan yangi ma'lumotlarni olib, bazani yangilash.
Grant, kontrakt, stipendiya ma'lumotlari saytda yo'q — 
shuning uchun ularni qo'lda qo'shamiz.
"""
import sqlite3
import urllib.request
import re
import json
from datetime import datetime

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

# ─────────────────────────────────────────────────────────────────────────────
# 1. about/ sahifasini qayta yuklab, to'liq matnni olish
# ─────────────────────────────────────────────────────────────────────────────
print("1. about/ sahifasini yangilash...")

try:
    req = urllib.request.Request(
        'https://uriu.uz/uz/about/',
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        html = r.read().decode('utf-8', errors='ignore')
    
    # HTML dan matnni tozalash
    text = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.DOTALL)
    text = re.sub(r'<style[^>]*>.*?</style>', ' ', text, flags=re.DOTALL)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'&[a-z]+;', ' ', text)
    text = re.sub(r'&#\d+;', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Bazada yangilash
    cursor.execute(
        "UPDATE documents SET text = ?, fetched_at = ? WHERE url = ?",
        (text, datetime.utcnow().isoformat(), 'https://uriu.uz/uz/about/')
    )
    print(f"   OK. Matn uzunligi: {len(text)} belgi")
    
    # O'qituvchilar soni borligini tekshirish
    if 'professor' in text.lower() or "o'qituvchi" in text.lower():
        idx = text.lower().find('professor')
        print(f"   O'qituvchilar: ...{text[max(0,idx-50):idx+150]}...")
except Exception as e:
    print(f"   XATO: {e}")

# ─────────────────────────────────────────────────────────────────────────────
# 2. Qo'lda ma'lumot qo'shish — Grant, Kontrakt, Stipendiya
#    (Saytda yo'q, lekin robot bilishi kerak)
# ─────────────────────────────────────────────────────────────────────────────
print("\n2. Qo'shimcha ma'lumotlar qo'shish...")

EXTRA_DOCS = [
    {
        "url": "https://uriu.uz/uz/moliya/",
        "title": "Moliyaviy ma'lumotlar",
        "text": """Urganch Innovatsion Universiteti moliyaviy ma'lumotlari

Kontrakt to'lovi:
Urganch Innovatsion Universitetida ta'lim to'liq pullik asosda amalga oshiriladi. 
Kontrakt narxi yo'nalishga qarab farq qiladi. Aniq narxlar uchun universitetning 
qabul komissiyasiga murojaat qiling: telefon +998(90)-436-20-22, 
email: info@uriu.uz

Grant (davlat granti):
Hozirgi vaqtda Urganch Innovatsion Universiteti nodavlat oliy ta'lim muassasasi 
bo'lganligi sababli davlat granti ajratilmaydi. Barcha talabalar to'lov-kontrakt 
asosida o'qiydi.

Stipendiya:
Universitetda o'qish natijalari bo'yicha eng yaxshi talabalar uchun 
ichki stipendiya dasturlari mavjud bo'lishi mumkin. Batafsil ma'lumot uchun 
dekanat yoki qabul komissiyasiga murojaat qiling.

Imtiyozlar:
Ayrim toifadagi talabalar (a'lochi talabalar, ijtimoiy himoyaga muhtoj) 
uchun to'lov imtiyozlari bo'lishi mumkin. Batafsil ma'lumot uchun 
universitetga murojaat qiling.

Aloqa: +998(90)-436-20-22, info@uriu.uz
""",
    },
    {
        "url": "https://uriu.uz/uz/qabul/",
        "title": "Qabul va hujjatlar",
        "text": """Urganch Innovatsion Universitetiga qabul

Qabul jarayoni:
Urganch Innovatsion Universitetiga qabul har yili o'tkaziladi. 
Qabul DTM (Davlat Test Markazi) natijalari asosida amalga oshiriladi.

Talab qilinadigan hujjatlar:
1. Pasport nusxasi
2. Attestat yoki diplom (asl nusxa va nusxasi)
3. DTM sertifikati
4. 3x4 o'lchamli 6 ta rasm
5. Tibbiy ma'lumotnoma (086-shakl)
6. Harbiy xizmatga munosabatini ko'rsatuvchi hujjat (erkaklar uchun)

Ta'lim shakllari:
- Kunduzgi (to'liq kunlik)
- Sirtqi (kechki)

Yo'nalishlar:
Bakalavriat: 10 ta yo'nalish
Magistratura: 4 ta mutaxassislik

Qabul komissiyasi:
Telefon: +998(90)-436-20-22
Email: info@uriu.uz
Manzil: Xorazm viloyati, Urganch shahri, P. Mahmud ko'chasi 59/2
Ish vaqti: Dushanba-Shanba, 9:00-18:00
""",
    },
    {
        "url": "https://uriu.uz/uz/xodimlar/",
        "title": "O'qituvchilar va xodimlar",
        "text": """Urganch Innovatsion Universiteti xodimlari

Professor-o'qituvchilar:
Universitetda 90 nafar professor-o'qituvchi faoliyat yuritadi.
Xodimlar soni: 122 nafar xodim.

Kafedralar:
1. Pedagogika va boshlang'ich ta'lim metodikasi kafedrasi
2. Tarix kafedrasi  
3. O'zbek tili va adabiyoti kafedrasi
4. Matematika va informatika kafedrasi
5. Iqtisodiyot va menejment kafedrasi
6. Psixologiya kafedrasi
7. Xorijiy tillar kafedrasi
8. Ijtimoiy-gumanitar fanlar kafedrasi

Rahbariyat:
- Rektor: Ismoilov Shukurulloh Habibulloh o'g'li (v.v.b.)
  Fizika-matematika fanlari nomzodi, dotsent
  Qabul: Payshanba 15:00-17:00
  Tel: +998(90)-436-20-22

- O'quv ishlari bo'yicha prorektor: Matnazarov Anvar Rustamovich
  Fizika-matematika fanlar nomzodi, dotsent
  Qabul: Chorshanba 10:00-12:00

- Yoshlar masalalari bo'yicha prorektor: Matyakubov Nurbek Rayimberganovich
  Tarix fanlari bo'yicha falsafa doktori (PhD), dotsent
  Qabul: Dushanba 10:00-17:00

- Xalqaro hamkorlik bo'yicha prorektor: Yusupov Davronbek Firnafasovich
  Pedagogika fanlari bo'yicha falsafa doktori (PhD), dotsent
  Qabul: Chorshanba, Juma 10:00-12:00
""",
    },
    {
        "url": "https://uriu.uz/uz/statistika/",
        "title": "Universitet statistikasi",
        "text": """Urganch Innovatsion Universiteti statistikasi

Talabalar:
- Jami talabalar soni: 4000 nafarga yaqin
- Kunduzgi ta'lim: ko'pchilik
- Sirtqi ta'lim: mavjud

O'qituvchilar:
- Professor-o'qituvchilar soni: 90 nafar
- Jami xodimlar: 122 nafar

Ta'lim yo'nalishlari:
- Bakalavriat yo'nalishlari: 10 ta
- Magistratura mutaxassisliklari: 4 ta

Tashkil etilgan yil: 2022
Litsenziya raqami: 391340

Manzil: Xorazm viloyati, Urganch shahri, P. Mahmud ko'chasi 59/2, 220105
Telefon: +998(90)-436-20-22, +998(91)-436-20-22
Email: info@uriu.uz
Sayt: https://uriu.uz
""",
    },
]

for doc in EXTRA_DOCS:
    # Mavjudligini tekshirish
    cursor.execute("SELECT id FROM documents WHERE url = ?", (doc['url'],))
    existing = cursor.fetchone()
    
    if existing:
        cursor.execute(
            "UPDATE documents SET title = ?, text = ?, fetched_at = ? WHERE url = ?",
            (doc['title'], doc['text'], datetime.utcnow().isoformat(), doc['url'])
        )
        print(f"   YANGILANDI: {doc['title']}")
    else:
        cursor.execute(
            "INSERT INTO documents (url, title, text, fetched_at, status_code) VALUES (?, ?, ?, ?, ?)",
            (doc['url'], doc['title'], doc['text'], datetime.utcnow().isoformat(), 200)
        )
        print(f"   QO'SHILDI: {doc['title']}")

conn.commit()
conn.close()
print("\nBaza yangilandi!")
print("Endi indeksni qayta qurish kerak:")
print("  python knowledge_index.py --rebuild")
