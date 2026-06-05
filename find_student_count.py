import sqlite3

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

# Find chunks with student count
cursor.execute("SELECT id, title, chunk_text FROM chunks WHERE chunk_text LIKE '%4000%' OR chunk_text LIKE '%talaba%'")
rows = cursor.fetchall()

print(f"Found {len(rows)} chunks with student information\n")

for chunk_id, title, text in rows[:5]:
    if '4000' in text:
        print(f"Chunk {chunk_id}: {title}")
        print(f"Text: {text[:500]}")
        print()

conn.close()
