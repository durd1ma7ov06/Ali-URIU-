#!/usr/bin/env python3
"""Bazadagi barcha xodimlar ma'lumotlarini tekshirish"""
import sqlite3

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

pages = [
    'https://uriu.uz/uz/rektorat/',
    'https://uriu.uz/uz/tuzilma/',
    'https://uriu.uz/uz/tsnd',
    'https://uriu.uz/uz/office_reg',
    'https://uriu.uz/uz/kafedralar',
    'https://uriu.uz/uz/markazlar_va_bolimlar/',
]

for url in pages:
    cursor.execute("SELECT title, text FROM documents WHERE url = ?", (url,))
    row = cursor.fetchone()
    print("=" * 80)
    print(f"URL: {url}")
    if row:
        print(f"Title: {row[0]}")
        print(f"Matn ({len(row[1])} belgi):")
        print(row[1][:2000])
    else:
        print("TOPILMADI!")
    print()

conn.close()
