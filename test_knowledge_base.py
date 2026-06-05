#!/usr/bin/env python3
"""
Test script to verify the knowledge base is working correctly.
Run this to test various queries about the university.
"""

from knowledge_qa import answer_university_question

def test_query(question):
    print("=" * 80)
    print(f"SAVOL: {question}")
    print("=" * 80)
    
    result = answer_university_question(question)
    
    if result['answered']:
        print(f"✅ JAVOB: {result['answer']}")
        print(f"\nEngine: {result['engine']}")
        if result['sources']:
            print(f"\nManbalar:")
            for source in result['sources'][:3]:  # Show top 3 sources
                print(f"  - {source['title']} ({source['score']})")
                print(f"    {source['source_url']}")
    else:
        print(f"❌ JAVOB TOPILMADI")
        print(f"Sabab: {result['reason']}")
    
    print()

def main():
    print("\n" + "=" * 80)
    print("UNIVERSITET BILIM BAZASI TEST")
    print("=" * 80)
    print()
    
    # Test queries
    queries = [
        "rektor kim",
        "urganch innovatsion universiteti rektori kim",
        "universitet haqida ma'lumot ber",
        "prorektorlar kimlar",
        "universitet qachon tashkil etilgan",
    ]
    
    for query in queries:
        test_query(query)
        print()
    
    print("=" * 80)
    print("TEST TUGADI")
    print("=" * 80)

if __name__ == "__main__":
    main()
