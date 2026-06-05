# Yangi Savol va Javob Qo'shish Qo'llanmasi

## 2 xil usul bor:

---

## USUL 1: Tayyor Javob (Tez, Bazasiz)
**Qachon ishlatiladi:** Oddiy suhbat savollari uchun (kayfiyat, maqtov, umumiy savollar)

**Fayl:** `main.py` → `UMUMIY_SAVOLLAR` lug'ati

### Qo'shish:
```python
UMUMIY_SAVOLLAR = {
    # ... mavjud savollar ...
    
    # YANGI SAVOL QO'SHISH:
    "savol matni": "Javob matni",
    
    # Misol:
    "universitetni yoqtirasizmi": "Ha, albatta! Bu juda ajoyib universitet.",
    "eng yaxshi yo'nalish qaysi": "Barcha yo'nalishlar zo'r, lekin IT yo'nalishi juda mashhur!",
}
```

### Mavjud savollar:
| Kalit so'z | Javob |
|-----------|-------|
| `qalaysiz` | Yaxshi, rahmat! Siz-chi? |
| `yaxshimisiz` | Yaxshi, rahmat! Siz-chi? |
| `nima yangilik` | Hamma narsa yaxshi! ... |
| `rahmat` | Arzimaydi! ... |
| `tashakkur` | Arzimaydi! ... |
| `zo'r ekan` | Rahmat! ... |
| `sun'iy intellekt nima` | Sun'iy intellekt haqida tushuntirish |
| `robot nima` | Robot haqida tushuntirish |
| `sen robotmisan` | Ha, men humanoid robotman! ... |

---

## USUL 2: Bilim Bazasidan Javob (Chuqur, Bazadan)
**Qachon ishlatiladi:** Universitet haqida aniq ma'lumot kerak bo'lganda

**Fayl:** `knowledge_qa.py` → `answer_university_question()` funksiyasi

### Query Expansion Qo'shish:
```python
# knowledge_qa.py faylida, answer_university_question() ichida:

elif "yangi kalit so'z" in q_lower:
    expanded_question = "kengaytirilgan qidiruv matni"

# Misol:
elif "grant" in q_lower or "stipendiya" in q_lower:
    expanded_question = "urganch innovatsion universiteti grant stipendiya talabalar moliyaviy yordam"
```

### Mavjud Query Expansionlar:
| Savol | Kengaytirilgan qidiruv |
|-------|----------------------|
| nechta talaba | urganch innovatsion universitetida nechta talaba o'qiydi |
| nechta o'qituvchi | urganch innovatsion universitetida nechta o'qituvchi ishlaydi |
| kafedralar | urganch innovatsion universitetida qanday kafedralar bor |
| qabul | urganch innovatsion universitetiga qabul jarayoni hujjatlar |
| kontrakt / to'lov / narx | urganch innovatsion universiteti kontrakt to'lov narxi |
| stipendiya | urganch innovatsion universiteti stipendiya talabalar |
| manzil / joylash | urganch innovatsion universiteti manzili qayerda joylashgan |
| telefon / aloqa | urganch innovatsion universiteti telefon raqami email |
| litsenziya / akkreditatsiya | urganch innovatsion universiteti litsenziya akkreditatsiya |
| yo'nalish | urganch innovatsion universitetida qanday yo'nalishlar |
| magistratura | urganch innovatsion universiteti magistratura mutaxassisliklari |
| bakalavriat | urganch innovatsion universiteti bakalavriat yo'nalishlari |

---

## USUL 3: Yangi Ma'lumot Bazaga Qo'shish
**Qachon ishlatiladi:** Bazada yo'q ma'lumot qo'shmoqchi bo'lsangiz

### Qadam 1: Yangi URL qo'shish
```bash
python knowledge_crawler.py --add-url "https://uriu.uz/uz/yangi-sahifa/"
```

### Qadam 2: Indeksni yangilash
```bash
python knowledge_index.py --rebuild
```

### Qadam 3: Test qilish
```bash
python knowledge_qa.py --ask "yangi savol"
```

---

## Misol: Yangi Savol Qo'shish

### Misol 1: "Universitetning maqsadi nima?" savoliga tayyor javob
`main.py` faylida `UMUMIY_SAVOLLAR` ga qo'shing:
```python
"maqsad nima": (
    "Urganch Innovatsion Universitetining asosiy maqsadi — "
    "zamonaviy, innovatsion fikrlovchi mutaxassislar tayyorlash va "
    "ta'lim orqali jamiyat taraqqiyotiga hissa qo'shish."
),
```

### Misol 2: "IT yo'nalishi haqida" savoliga baza javob
`knowledge_qa.py` da query expansion qo'shing:
```python
elif "it yo'nalishi" in q_lower or "dasturlash" in q_lower:
    expanded_question = "urganch innovatsion universiteti IT axborot texnologiyalari dasturlash yo'nalishi"
```

---

## Test Qilish

Har qanday o'zgarishdan keyin test qiling:
```bash
python knowledge_qa.py --ask "yangi savolingiz"
```

Yoki to'liq test:
```bash
python final_test.py
```

---

## Muhim Eslatmalar

1. **Kalit so'z** — foydalanuvchi aytgan gapda shu so'z bo'lsa, javob beriladi
2. **Kichik harf** — kalit so'zlar kichik harfda yozilishi kerak
3. **Qisqa javob** — javob 1-3 jumladan oshmasin (ovoz uchun)
4. **Uzbek tilida** — barcha javoblar o'zbek tilida bo'lsin
