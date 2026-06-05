#!/usr/bin/env python3
"""Saytdan kafedralar mudirlari va to'liq xodimlar ma'lumotlarini olish"""
import urllib.request, re, sqlite3
from datetime import datetime, timezone

def fetch_text(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as r:
            html = r.read().decode('utf-8', errors='ignore')
        text = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.DOTALL)
        text = re.sub(r'<style[^>]*>.*?</style>', ' ', text, flags=re.DOTALL)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'&[a-z]+;', ' ', text)
        text = re.sub(r'&#\d+;', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    except Exception as e:
        print(f"  XATO {url}: {e}")
        return None

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()
now = datetime.now(timezone.utc).isoformat()

# ─── 1. Kafedralar sahifalarini yuklab olish ───────────────────────────────
kafedra_urls = [
    ('https://uriu.uz/uz/kafedra/ozb-xor-filologiya/', "O'zbek va xorijiy filologiya kafedrasi"),
    ('https://uriu.uz/uz/kafedra/iqtisod-axborot/', "Iqtisod va axborot texnologiyalari kafedrasi"),
    ('https://uriu.uz/uz/kafedra/pedagogika/', "Pedagogika va boshlang'ich ta'lim metodikasi kafedrasi"),
    ('https://uriu.uz/uz/kafedra/tarix/', "Tarix kafedrasi"),
]

print("KAFEDRALAR SAHIFALARINI YUKLAB OLISH...")
for url, title in kafedra_urls:
    text = fetch_text(url)
    if text and len(text) > 100:
        cursor.execute("SELECT id FROM documents WHERE url=?", (url,))
        if cursor.fetchone():
            cursor.execute("UPDATE documents SET title=?, text=?, fetched_at=? WHERE url=?",
                           (title, text, now, url))
            print(f"  YANGILANDI: {title} ({len(text)} belgi)")
        else:
            cursor.execute("INSERT INTO documents (url,title,text,fetched_at,status_code) VALUES(?,?,?,?,200)",
                           (url, title, text, now))
            print(f"  QO'SHILDI: {title} ({len(text)} belgi)")
    else:
        print(f"  BO'SH/XATO: {title}")

# ─── 2. Markazlar sahifalarini yuklab olish ────────────────────────────────
markaz_urls = [
    ('https://uriu.uz/uz/markaz/axborot-resurs/', "Axborot resurs markazi"),
    ('https://uriu.uz/uz/markaz/raqamli-talim/', "Raqamli ta'lim texnologiyalar bo'limi"),
    ('https://uriu.uz/uz/markaz/sport/', "Sport klubi"),
]

print("\nMARKAZLAR SAHIFALARINI YUKLAB OLISH...")
for url, title in markaz_urls:
    text = fetch_text(url)
    if text and len(text) > 100:
        cursor.execute("SELECT id FROM documents WHERE url=?", (url,))
        if cursor.fetchone():
            cursor.execute("UPDATE documents SET title=?, text=?, fetched_at=? WHERE url=?",
                           (title, text, now, url))
            print(f"  YANGILANDI: {title} ({len(text)} belgi)")
        else:
            cursor.execute("INSERT INTO documents (url,title,text,fetched_at,status_code) VALUES(?,?,?,?,200)",
                           (url, title, text, now))
            print(f"  QO'SHILDI: {title} ({len(text)} belgi)")
    else:
        print(f"  BO'SH/XATO: {title}")

# ─── 3. Mavjud sahifalarni yangilash ──────────────────────────────────────
refresh_urls = [
    ('https://uriu.uz/uz/rektorat/',          "Rektorat"),
    ('https://uriu.uz/uz/tsnd',               "Ta'lim sifatini nazorat qilish departamenti"),
    ('https://uriu.uz/uz/office_reg',         "Akademik faoliyat va registrator departamenti"),
    ('https://uriu.uz/uz/kafedralar',         "Kafedralar"),
    ('https://uriu.uz/uz/markazlar_va_bolimlar/', "Markazlar va bo'limlar"),
]

print("\nMAVJUD SAHIFALARNI YANGILASH...")
for url, title in refresh_urls:
    text = fetch_text(url)
    if text and len(text) > 100:
        cursor.execute("UPDATE documents SET text=?, fetched_at=? WHERE url=?", (text, now, url))
        print(f"  YANGILANDI: {title} ({len(text)} belgi)")
    else:
        print(f"  BO'SH/XATO: {title}")

# ─── 4. To'liq xodimlar ma'lumotini qo'lda qo'shish ──────────────────────
print("\nTO'LIQ XODIMLAR MA'LUMOTINI QO'SHISH...")

FULL_STAFF_DOC = {
    "url": "https://uriu.uz/uz/barcha-xodimlar/",
    "title": "Barcha xodimlar va kafedralar mudirlari",
    "text": """Urganch Innovatsion Universiteti — To'liq xodimlar ro'yxati

=== REKTORAT ===

Rektor (v.v.b.):
  Ismoilov Shukurulloh Habibulloh o'g'li
  Ilmiy daraja: Fizika-matematika fanlari nomzodi, dotsent
  Qabul: Payshanba 15:00–17:00
  Tel: +998(90)-436-20-22
  Email: uriu@urgiu.uz

Strategik rivojlanish bo'yicha rektor maslahatchisi:
  Jumaboyev Farrux Madaminovich
  Tel: +998(90)-436-20-22
  Email: uriu@urgiu.uz

O'quv ishlari bo'yicha prorektor:
  Matnazarov Anvar Rustamovich
  Ilmiy daraja: Fizika-matematika fanlar nomzodi, dotsent
  Qabul: Chorshanba 10:00–12:00
  Tel: +998(90)-436-20-22
  Email: MatnazarovAnvar@urgiu.uz

Yoshlar masalalari va ma'naviy-ma'rifiy ishlari bo'yicha prorektor:
  Matyakubov Nurbek Rayimberganovich
  Ilmiy daraja: Tarix fanlari bo'yicha falsafa doktori (PhD), dotsent
  Qabul: Dushanba 10:00–17:00
  Tel: +998(91)-436-20-22
  Email: MatyakubovNurbek@urgiu.uz

Xalqaro hamkorlik aloqalari bo'yicha prorektor:
  Yusupov Davronbek Firnafasovich
  Ilmiy daraja: Pedagogika fanlari bo'yicha falsafa doktori (PhD), dotsent
  Qabul: Chorshanba, Juma 10:00–12:00
  Tel: +998(90)-436-20-22
  Email: uriu@urgiu.uz

Rektor maslahatchisi:
  Matsapayev G'ayratbek Jumanyazovich
  Tel: +998(90)-436-20-22
  Email: uriu@urgiu.uz

=== TA'LIM SIFATINI NAZORAT QILISH DEPARTAMENTI ===

Departament boshlig'i:
  Saidov Yuldash Razzakovich
  Tel: +998(90)-436-20-22
  Email: uriu@urgiu.uz

Departament mutaxassisi:
  San'atbekov Asadbek San'atbek o'g'li

Departament vazifalari:
  - Ta'lim sifatini baholash va nazorat qilish
  - Milliy va xalqaro ta'lim standartlariga muvofiqlikni ta'minlash
  - Talabalar ta'lim natijalarini tahlil qilish
  - O'qituvchilar metodikasini takomillashtirish

=== AKADEMIK FAOLIYAT VA REGISTRATOR DEPARTAMENTI ===

Departament boshlig'i:
  Nafasov Izzatbek Shernafasovich
  Qabul: Dushanba–Shanba 9:00–17:00
  Tel: +998(90)-436-20-22
  Email: uriu@urgiu.uz

Xodimlar:
  Yuldoshev Jo'shqinbek Erkaboy o'g'li — O'quv ishlari bo'yicha dispetcher
  Jumabayev Ixlosbek Umidjon o'g'li — Ta'limni kredit tizimini boshqarish bo'limi bosh mutaxassisi
  Nurjonov Xumoyun — Ta'limni kredit tizimini boshqarish bo'limi bosh mutaxassisi

Xizmatlar:
  - Talabalar uchun shartnoma shakllantirish
  - Fanlar katalogi haqida ma'lumot berish
  - Diplom va ilovalar berish
  - Transkript ma'lumotlarini taqdim etish
  - GPA ko'rsatgichlarini hisoblash
  - Akademik mobillik hujjatlari

=== KAFEDRALAR ===

1. O'zbek va xorijiy filologiya kafedrasi
   Yo'nalishlar: O'zbek tili va adabiyoti, Xorijiy tillar

2. Iqtisod va axborot texnologiyalari kafedrasi
   Yo'nalishlar: Iqtisodiyot, Axborot texnologiyalari, Dasturlash

3. Pedagogika va boshlang'ich ta'lim metodikasi kafedrasi
   Yo'nalishlar: Boshlang'ich ta'lim, Pedagogika, Psixologiya

4. Tarix kafedrasi
   Yo'nalishlar: Tarix, Ijtimoiy fanlar

=== MARKAZLAR VA BO'LIMLAR ===

Bo'limlar:
  Xudoyberganova Sharqiya Inoyat qizi — Sport klubi rahbari
  Sobirov Asadbek Umidbekovich — Raqamli ta'lim texnologiyalar bo'limi
  Davletov Xurshid Yuldashevich — Ma'naviyat va ma'rifat bo'limi
  Bekchanova Nazokat Ibodullayevna — Xotin-qizlar maslahat kengashi
  Narboyev Zoxid O'ktamovich — Xodimlar bo'limi
  Karimova Mahliyo Atobayevna — Matbuot xizmati
  Narmetova Dilfuza Djumanazarovna — Devonxona va arxiv

Markazlar:
  Salimova Sevara — Axborot resurs markazi

=== UMUMIY STATISTIKA ===

  Professor-o'qituvchilar: 90 nafar
  Jami xodimlar: 122 nafar
  Talabalar: 4000 nafarga yaqin
  Bakalavriat yo'nalishlari: 10 ta
  Magistratura mutaxassisliklari: 4 ta
  Tashkil etilgan: 2022-yil
  Litsenziya: 391340-sonli

=== ALOQA ===

  Manzil: Xorazm viloyati, Urganch shahri, P. Mahmud ko'chasi 59/2, 220105
  Tel: +998(90)-436-20-22, +998(91)-436-20-22
  Email: info@uriu.uz
  Sayt: https://uriu.uz
  Ish vaqti: Dushanba–Shanba 9:00–18:00
""",
}

cursor.execute("SELECT id FROM documents WHERE url=?", (FULL_STAFF_DOC["url"],))
if cursor.fetchone():
    cursor.execute("UPDATE documents SET title=?, text=?, fetched_at=? WHERE url=?",
                   (FULL_STAFF_DOC["title"], FULL_STAFF_DOC["text"], now, FULL_STAFF_DOC["url"]))
    print(f"  YANGILANDI: {FULL_STAFF_DOC['title']}")
else:
    cursor.execute("INSERT INTO documents (url,title,text,fetched_at,status_code) VALUES(?,?,?,?,200)",
                   (FULL_STAFF_DOC["url"], FULL_STAFF_DOC["title"], FULL_STAFF_DOC["text"], now))
    print(f"  QO'SHILDI: {FULL_STAFF_DOC['title']}")

conn.commit()

# Jami hujjatlar soni
cursor.execute("SELECT COUNT(*) FROM documents")
total = cursor.fetchone()[0]
print(f"\nJami hujjatlar: {total} ta")

conn.close()
print("\nBaza yangilandi! Indeksni qayta qurish boshlanyapti...")
