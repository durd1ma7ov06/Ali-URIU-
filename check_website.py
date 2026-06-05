#!/usr/bin/env python3
"""Check university website for missing information"""
import urllib.request
import re

urls = [
    'https://uriu.uz/uz/about/',
    'https://uriu.uz/uz/direction/',
    'https://uriu.uz/uz/kelajakka-qadam/',
    'https://uriu.uz/uz/contact/',
    'https://uriu.uz/uz/rektorat/',
    'https://uriu.uz/uz/kafedralar',
    'https://uriu.uz/uz/markazlar_va_bolimlar/',
]
keywords = ['grant', 'stipendiya', 'kontrakt', 'narx', "to'lov", 'imtiyoz', 'chegirma', 'o\'qituvchi', 'professor']

print("SAYTDA KALIT SO'ZLAR QIDIRISH")
print("=" * 60)

for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as r:
            html = r.read().decode('utf-8', errors='ignore')
            text = re.sub(r'<[^>]+>', ' ', html)
            text = re.sub(r'\s+', ' ', text)
            found = [kw for kw in keywords if kw.lower() in text.lower()]
            status = ', '.join(found) if found else "YO'Q"
            print(f"\n{url}")
            print(f"  Topilgan: {status}")
            
            # Show context for found keywords
            for kw in found[:2]:
                idx = text.lower().find(kw.lower())
                if idx >= 0:
                    snippet = text[max(0,idx-60):idx+120].strip()
                    print(f"  [{kw}]: ...{snippet}...")
    except Exception as e:
        print(f"\n{url}")
        print(f"  XATO: {e}")
