import sqlite3

conn = sqlite3.connect('university_knowledge/knowledge.sqlite')
cursor = conn.cursor()

print("=" * 80)
print("DATABASE SCHEMA")
print("=" * 80)

cursor.execute("SELECT sql FROM sqlite_master WHERE type='table'")
for row in cursor.fetchall():
    if row[0]:
        print(row[0])
        print()

print("=" * 80)
print("SAMPLE DATA FROM documents TABLE")
print("=" * 80)

cursor.execute("PRAGMA table_info(documents)")
columns = cursor.fetchall()
print("Columns:", [col[1] for col in columns])
print()

cursor.execute("SELECT * FROM documents LIMIT 1")
sample = cursor.fetchone()
if sample:
    for i, col in enumerate(columns):
        print(f"{col[1]}: {sample[i]}")

conn.close()
