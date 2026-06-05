#!/usr/bin/env python3
"""Bazadagi barcha ma'lumotlarni tekshirish"""
import sqlite3

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

# Barcha dokumentlar va ularning mazmuni
cursor.execute("SELECT id, url, title, text FROM documents ORDER BY id")
docs = cursor.fetchall()

keywords = [
    'grant', 'stipendiya', 'kontrakt', "to'lov", 'narx', 'qancha',
    'manzil', 'adres', 'ko\'cha', 'xorazm', 'urganch',
    'litsenziya', 'akkreditatsiya',
    'o\'qituvchi', 'professor', 'xodim',
    'kutubxona', 'yotoqxona', 'sport',
    'qabul', 'hujjat', 'imtihon',
    'xalqaro', 'hamkorlik', 'dastur',
]

print("=" * 80)
print("BAZADAGI BARCHA DOKUMENTLAR VA KALIT SO'ZLAR")
print("=" * 80)

for doc_id, url, title, text in docs:
    found = [kw for kw in keywords if kw.lower() in (text or '').lower()]
    print(f"\n[{doc_id}] {title or '(sarlavhasiz)'}")
    print(f"     URL: {url}")
    if found:
        print(f"     Topilgan kalit so'zlar: {', '.join(found)}")
    else:
        print(f"     Kalit so'zlar: YO'Q")

print("\n" + "=" * 80)
print("MAXSUS QIDIRUV: GRANT, KONTRAKT, STIPENDIYA")
print("=" * 80)

for kw in ['grant', 'stipendiya', 'kontrakt', "to'lov", 'manzil', 'adres', 'ko\'cha']:
    cursor.execute(f"SELECT id, title, text FROM documents WHERE LOWER(text) LIKE ?", (f'%{kw}%',))
    rows = cursor.fetchall()
    print(f"\n'{kw}' — {len(rows)} ta dokument:")
    for doc_id, title, text in rows:
        idx = text.lower().find(kw.lower())
        snippet = text[max(0,idx-80):idx+150].strip() if idx >= 0 else ''
        print(f"  [{doc_id}] {title}")
        print(f"       ...{snippet}...")

conn.close()
