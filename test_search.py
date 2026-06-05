#!/usr/bin/env python3
"""Test search for rector query"""

from knowledge_index import search_knowledge

# Test different rector queries
queries = [
    "urganch innovatsion universiteti rektori kimligini ayt",
    "rektor kim",
    "universitet rektori",
    "Ismoilov Shukurulloh",
]

for query in queries:
    print("=" * 80)
    print(f"QUERY: {query}")
    print("=" * 80)
    
    results = search_knowledge(query, top_k=5)
    
    if not results:
        print("No results found!")
    else:
        for i, result in enumerate(results, 1):
            print(f"\n{i}. Score: {result.get('score', 0):.4f}")
            print(f"   Title: {result.get('title', 'N/A')}")
            print(f"   URL: {result.get('source_url', 'N/A')}")
            print(f"   Text preview: {result.get('chunk_text', '')[:200]}...")
    
    print()
