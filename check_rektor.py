import sqlite3
import json

# 1. Bazadagi barcha dokumentlarni ko'rish
print("=" * 80)
print("BAZADAGI BARCHA DOKUMENTLAR")
print("=" * 80)

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

cursor.execute('SELECT url, title FROM documents')
docs = cursor.fetchall()
for i, (url, title) in enumerate(docs, 1):
    print(f"{i}. {title[:70]}")
    print(f"   URL: {url}")
    print()

# 2. "rektor" so'zi bor dokumentlarni qidirish
print("=" * 80)
print("'REKTOR' SO'ZI BOR DOKUMENTLAR")
print("=" * 80)

cursor.execute("""
    SELECT url, title, text 
    FROM documents 
    WHERE LOWER(text) LIKE '%rektor%' 
    OR LOWER(title) LIKE '%rektor%'
""")

rektor_docs = cursor.fetchall()
print(f"Topildi: {len(rektor_docs)} ta dokument\n")

for url, title, content in rektor_docs:
    print(f"Dokument: {title}")
    print(f"URL: {url}")
    
    # "rektor" so'zi atrofidagi matnni ko'rsatish
    content_lower = content.lower()
    idx = content_lower.find('rektor')
    if idx != -1:
        start = max(0, idx - 100)
        end = min(len(content), idx + 200)
        snippet = content[start:end]
        print(f"Kontekst: ...{snippet}...")
    print()
    print("-" * 80)
    print()

# 3. Chunks faylini tekshirish
print("=" * 80)
print("CHUNKS.JSONL FAYLIDA 'REKTOR' QIDIRISH")
print("=" * 80)

try:
    with open('university_knowledge/chunks.jsonl', 'r', encoding='utf-8') as f:
        chunks = [json.loads(line) for line in f]
    
    rektor_chunks = [c for c in chunks if 'rektor' in c.get('chunk_text', '').lower()]
    print(f"Topildi: {len(rektor_chunks)} ta chunk\n")
    
    for i, chunk in enumerate(rektor_chunks[:5], 1):  # Faqat birinchi 5 ta
        print(f"Chunk {i}:")
        print(f"  Title: {chunk.get('title', 'N/A')}")
        print(f"  URL: {chunk.get('source_url', 'N/A')}")
        print(f"  Text: {chunk.get('chunk_text', '')[:300]}...")
        print()
except Exception as e:
    print(f"Xato: {e}")

conn.close()
