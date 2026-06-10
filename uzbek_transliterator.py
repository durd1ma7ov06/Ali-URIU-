"""
uzbek_transliterator.py — Transliterates Uzbek Cyrillic to Uzbek Latin.
Used to standardise voice inputs from Google STT, which can return Cyrillic script.
"""
from __future__ import annotations
import re

# Cyrillic to Latin mapping for individual characters
_CYRILLIC_TO_LATIN_MAP = {
    'А': 'A', 'а': 'a',
    'Б': 'B', 'б': 'b',
    'В': 'V', 'в': 'v',
    'Г': 'G', 'г': 'g',
    'Д': 'D', 'д': 'd',
    'Ё': 'Yo', 'ё': 'yo',
    'Ж': 'J', 'ж': 'j',
    'З': 'Z', 'з': 'z',
    'И': 'I', 'и': 'i',
    'Й': 'Y', 'й': 'y',
    'К': 'K', 'к': 'k',
    'Л': 'L', 'л': 'l',
    'М': 'M', 'м': 'm',
    'Н': 'N', 'н': 'n',
    'О': 'O', 'о': 'o',
    'П': 'P', 'п': 'p',
    'Р': 'R', 'р': 'r',
    'С': 'S', 'с': 's',
    'Т': 'T', 'т': 't',
    'У': 'U', 'у': 'u',
    'Ф': 'F', 'ф': 'f',
    'Х': 'X', 'х': 'x',
    'Ц': 'Ts', 'ц': 'ts',
    'Ч': 'Ch', 'ч': 'ch',
    'Ш': 'Sh', 'ш': 'sh',
    'Щ': 'Sh', 'щ': 'sh',
    'Ъ': "'", 'ъ': "'",
    'Ы': 'I', 'ы': 'i',
    'Ь': '', 'ь': '',
    'Э': 'E', 'э': 'e',
    'Ю': 'Yu', 'ю': 'yu',
    'Я': 'Ya', 'я': 'ya',
    'Ў': "O'", 'ў': "o'",
    'Қ': 'Q', 'қ': 'q',
    'Ғ': "G'", 'ғ': "g'",
    'Ҳ': 'H', 'ҳ': 'h'
}

# Vowels in Cyrillic to check for "Ye" rule
_CYRILLIC_VOWELS = set("АЕЁИОУЭЮЯЎаеёиоуэюяў")

def cyrillic_to_latin(text: str) -> str:
    """
    Converts Uzbek Cyrillic text to Uzbek Latin.
    Preserves existing Latin characters and symbols.
    """
    if not text:
        return ""
        
    result = []
    i = 0
    n = len(text)
    
    while i < n:
        char = text[i]
        
        # Rule for E / e (Cyrillic):
        # Transliterated to "Ye" / "ye" at the beginning of a word or after a vowel.
        # Otherwise, transliterated to "E" / "e".
        if char == 'Е' or char == 'е':
            is_upper = (char == 'Е')
            # Check if at the beginning of a word or after a vowel
            is_word_start = (i == 0 or not text[i-1].isalnum())
            is_after_vowel = (i > 0 and text[i-1] in _CYRILLIC_VOWELS)
            
            if is_word_start or is_after_vowel:
                result.append("Ye" if is_upper else "ye")
            else:
                result.append("E" if is_upper else "e")
        elif char in _CYRILLIC_TO_LATIN_MAP:
            result.append(_CYRILLIC_TO_LATIN_MAP[char])
        else:
            result.append(char)
        i += 1
        
    return "".join(result)
