import json

with open('university_knowledge/chunks.jsonl', 'r', encoding='utf-8') as f:
    chunks = [json.loads(line) for line in f]

rektor_chunks = [c for c in chunks if 'rektorat' in c.get('source_url', '').lower()]

print(f"Total Rektorat chunks: {len(rektor_chunks)}\n")

for i, chunk in enumerate(rektor_chunks, 1):
    print(f"{'=' * 80}")
    print(f"CHUNK {i}")
    print(f"{'=' * 80}")
    print(f"Title: {chunk.get('title', 'N/A')}")
    print(f"URL: {chunk.get('source_url', 'N/A')}")
    print(f"Chunk index: {chunk.get('chunk_index', 'N/A')}")
    print(f"Token estimate: {chunk.get('token_estimate', 'N/A')}")
    print(f"\nText:\n{chunk.get('chunk_text', '')}\n")
