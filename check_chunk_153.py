import sqlite3

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

cursor.execute("SELECT id, source_url, title, chunk_index, chunk_text FROM chunks WHERE id = 153")
row = cursor.fetchone()

if row:
    print(f"Chunk ID: {row[0]}")
    print(f"URL: {row[1]}")
    print(f"Title: {row[2]}")
    print(f"Chunk index: {row[3]}")
    print(f"\nText:\n{row[4]}")
else:
    print("Chunk 153 not found")

conn.close()
