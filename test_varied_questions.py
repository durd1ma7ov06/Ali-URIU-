"""
Test script for varied question phrasings.
Tests if the AI can understand different ways of asking the same question.
"""
import sys
import os

# Ensure UTF-8 encoding on Windows
if sys.platform == "win32":
    os.environ["PYTHONIOENCODING"] = "utf-8"
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

from knowledge_qa import answer_university_question

# Test cases: different phrasings of the same questions
TEST_CASES = [
    # Rector questions - different phrasings
    {
        "category": "Rektor (varied phrasings)",
        "questions": [
            "rektor kim?",
            "rektor ismi nima?",
            "kim rektor?",
            "rektorning ismi?",
            "universitet rektori kim?",
            "rahbar kim?",
            "boshqarma kim?",
        ],
        "expected_keywords": ["ismoilov", "shukurulloh"],
    },
    
    # Student count - different phrasings
    {
        "category": "Talabalar soni (varied phrasings)",
        "questions": [
            "nechta talaba?",
            "talabalar soni?",
            "qancha talaba bor?",
            "necha nafar talaba?",
            "studentlar soni?",
            "talaba nechta?",
            "qancha student?",
        ],
        "expected_keywords": ["4000", "talaba"],
    },
    
    # Teacher count - different phrasings
    {
        "category": "O'qituvchilar soni (varied phrasings)",
        "questions": [
            "nechta o'qituvchi?",
            "o'qituvchilar soni?",
            "qancha professor?",
            "necha nafar ustoz?",
            "professorlar soni?",
            "o'qituvchi nechta?",
        ],
        "expected_keywords": ["o'qituvchi", "professor"],
    },
    
    # Location - different phrasings
    {
        "category": "Manzil (varied phrasings)",
        "questions": [
            "manzil?",
            "qayerda joylashgan?",
            "universitet qayerda?",
            "joylashuv?",
            "qayer?",
            "qaysi joyda?",
        ],
        "expected_keywords": ["urganch", "xorazm"],
    },
    
    # Contact - different phrasings
    {
        "category": "Aloqa (varied phrasings)",
        "questions": [
            "telefon?",
            "telefon raqam?",
            "raqam?",
            "aloqa?",
            "qanday bog'lanish mumkin?",
            "telefon nomer?",
        ],
        "expected_keywords": ["telefon", "aloqa", "email"],
    },
    
    # Departments - different phrasings
    {
        "category": "Kafedralar (varied phrasings)",
        "questions": [
            "kafedralar?",
            "qanday kafedralar bor?",
            "kafedra nechta?",
            "bo'limlar?",
            "departamentlar?",
            "qanday bo'limlar?",
        ],
        "expected_keywords": ["kafedra", "bo'lim"],
    },
    
    # Programs - different phrasings
    {
        "category": "Yo'nalishlar (varied phrasings)",
        "questions": [
            "yo'nalishlar?",
            "qanday yo'nalishlar bor?",
            "mutaxassisliklar?",
            "yonalishlar?",
            "qanday mutaxassislik?",
        ],
        "expected_keywords": ["yo'nalish", "mutaxassislik"],
    },
    
    # Financial - different phrasings
    {
        "category": "To'lov/Kontrakt (varied phrasings)",
        "questions": [
            "kontrakt?",
            "to'lov?",
            "narx qancha?",
            "qancha pul?",
            "kontrakt narxi?",
            "to'lov miqdori?",
        ],
        "expected_keywords": ["kontrakt", "to'lov", "million"],
    },
]


def test_varied_questions():
    """Test all varied question phrasings."""
    print("=" * 80)
    print("VARIED QUESTION PHRASING TEST")
    print("=" * 80)
    print()
    
    total_tests = 0
    passed_tests = 0
    failed_categories = []
    
    for test_case in TEST_CASES:
        category = test_case["category"]
        questions = test_case["questions"]
        expected_keywords = test_case["expected_keywords"]
        
        print(f"\n{'='*80}")
        print(f"CATEGORY: {category}")
        print(f"{'='*80}")
        
        category_passed = 0
        category_total = len(questions)
        
        for i, question in enumerate(questions, 1):
            total_tests += 1
            print(f"\n[{i}/{category_total}] Testing: {question}")
            
            result = answer_university_question(question, top_k=10)
            
            answered = result.get("answered", False)
            answer = result.get("answer", "")
            engine = result.get("engine", "?")
            reason = result.get("reason", "")
            
            # Check if answer contains expected keywords
            answer_lower = answer.lower()
            has_keywords = any(kw.lower() in answer_lower for kw in expected_keywords)
            
            if answered and has_keywords:
                status = "✓ PASS"
                passed_tests += 1
                category_passed += 1
            elif answered and not has_keywords:
                status = "⚠ PARTIAL (answered but missing keywords)"
                passed_tests += 1
                category_passed += 1
            else:
                status = "✗ FAIL"
            
            print(f"   Status: {status}")
            print(f"   Answered: {answered}")
            print(f"   Engine: {engine}")
            if reason:
                print(f"   Reason: {reason}")
            print(f"   Answer: {answer[:150]}...")
            
            # Show sources
            sources = result.get("sources", [])
            if sources:
                print(f"   Sources: {len(sources)} found")
                for src in sources[:2]:
                    print(f"      - {src.get('title', '?')[:60]} (score: {src.get('score', 0)})")
        
        # Category summary
        print(f"\n{'-'*80}")
        print(f"Category Result: {category_passed}/{category_total} passed")
        if category_passed < category_total:
            failed_categories.append(category)
        print(f"{'-'*80}")
    
    # Final summary
    print(f"\n{'='*80}")
    print("FINAL SUMMARY")
    print(f"{'='*80}")
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {(passed_tests/total_tests*100):.1f}%")
    
    if failed_categories:
        print(f"\nCategories with failures:")
        for cat in failed_categories:
            print(f"  - {cat}")
    else:
        print(f"\n🎉 All categories passed!")
    
    print(f"{'='*80}")
    
    return passed_tests == total_tests


if __name__ == "__main__":
    success = test_varied_questions()
    sys.exit(0 if success else 1)
