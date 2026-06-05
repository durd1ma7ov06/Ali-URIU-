# University Knowledge RAG Plan

## Maqsad

Robot o'rnatilgan universitet haqida o'zbek tilida aniq, rasmiy va ishonchli javob bera olishi kerak. Universitetga oid savollar internetga real vaqt rejimida yuborilmaydi; javoblar oldindan yig'ilgan lokal bilim bazasidan olinadi. Oddiy umumiy AI savollari esa mavjud OpenRouter/Gemini oqimi orqali ishlashda davom etadi.

Asosiy manba: universitetning rasmiy web sayti. Admin panel yoki ichki API yo'q deb hisoblanadi.

## Yakuniy Natija

Ish tugaganda quyidagilar bo'lishi kerak:

- Universitet rasmiy saytidan sahifalarni aylanib chiqadigan crawler.
- Sahifalardan tozalangan matn va metadata saqlanadigan lokal baza.
- Matnlarni kichik bo'laklarga ajratib, embedding/index qiladigan pipeline.
- Robot savolni universitetga oid deb topsa, lokal knowledge bazadan javob topadigan RAG tizimi.
- Robot javobni faqat topilgan rasmiy ma'lumotlarga asoslab beradi.
- Ma'lumot topilmasa, robot taxmin qilmaydi va buni ochiq aytadi.
- Tizim offline knowledge mode'da ishlaydi; internet faqat crawler yangilash yoki umumiy AI javoblari uchun kerak bo'ladi.

## Tavsiya Qilingan Arxitektura

```
university_knowledge/
  sources.yaml              # crawl qilinadigan domen/start URL/exclude qoidalar
  raw_pages.jsonl           # webdan olingan toza sahifa matnlari
  chunks.jsonl              # bo'laklangan matnlar
  knowledge.sqlite          # hujjatlar, chunklar, metadata, hashlar
  vector_index/             # embedding index fayllari
```

Asosiy modullar:

```
knowledge_crawler.py        # rasmiy saytni crawl qiladi
knowledge_index.py          # matnni chunk qiladi, embedding/index yaratadi
knowledge_qa.py             # savolga mos chunklarni topadi va javob tayyorlaydi
```

Robot integratsiyasi:

```
main.py / main_rpi.py
  STT text
  -> movement intent
  -> face greeting
  -> university knowledge intent
  -> local RAG answer
  -> normal AI fallback
```

## Bosqichlar

### 1. Knowledge Manba Va Crawler

Vazifa:
- `university_knowledge/sources.yaml` yaratish.
- Rasmiy saytning start URL manzilini, allowed domainlarni va exclude patternlarni saqlash.
- `knowledge_crawler.py` yaratish.
- Crawler rasmiy sayt ichidagi sahifalarni aylanib chiqadi.
- HTMLdan asosiy matnni ajratadi.
- Menu, footer, script, style, nav kabi keraksiz qismlarni olib tashlaydi.
- Har sahifa uchun URL, title, text, fetched_at, content_hash saqlaydi.

Natija:
- `raw_pages.jsonl` va `knowledge.sqlite` ichida rasmiy sayt sahifalari bo'ladi.

Qabul mezoni:
- Crawler faqat ruxsat berilgan domen ichida yuradi.
- Takroriy URLlarni qayta-qayta yuklamaydi.
- 404, timeout, encoding xatolarida yiqilmaydi.
- Har sahifada kamida URL, title, text va hash bor.

### 2. Text Cleaning, Chunking Va Index

Vazifa:
- `knowledge_index.py` yaratish.
- `raw_pages.jsonl` yoki `knowledge.sqlite`dagi sahifalarni o'qish.
- Matnni tozalash:
  - ortiqcha whitespace
  - takrorlangan menu/footer matnlari
  - juda qisqa yoki bo'sh sahifalar
- Matnni mantiqli chunklarga bo'lish.
- Har chunkga source_url, title, chunk_index, text biriktirish.
- Embedding yaratish.
- Lokal qidiruv indexini saqlash.

Embedding yondashuvi:
- Best practice: lokal multilingual sentence-transformers modeli.
- Agar dependency og'ir bo'lsa, vaqtincha BM25/TF-IDF fallback bo'lishi mumkin.
- Yakuniy maqsad: semantik qidiruv.

Natija:
- `chunks.jsonl`
- `knowledge.sqlite` ichida `documents` va `chunks`
- `vector_index/` ichida qidiruv indexi

Qabul mezoni:
- Bir sahifa juda katta bo'lsa, bir nechta chunkga bo'linadi.
- Chunklar manba URL bilan bog'langan bo'ladi.
- Index qayta build qilganda eski noto'g'ri ma'lumotlar tozalanadi.
- O'zbekcha savollar uchun mos chunklar topilishi kerak.

### 3. University RAG Answer Engine

Vazifa:
- `knowledge_qa.py` yaratish.
- Savolni qabul qiladi.
- Savol universitetga oidmi yoki umumiy savolmi, aniqlaydi.
- Universitetga oid bo'lsa:
  - lokal indexdan eng mos 3-5 chunkni topadi.
  - AI javobini faqat shu chunklar asosida yaratadi.
  - Javobni o'zbek tilida, qisqa va ovozga mos qilib beradi.
- Agar mos chunk topilmasa:
  - taxmin qilmaydi.
  - "Bu ma'lumot lokal universitet bazasida topilmadi" mazmunida javob beradi.

Natija:
- `answer_university_question(question)` kabi API.
- Javob bilan birga topilgan manbalar logga chiqadi.

Qabul mezoni:
- Javob rasmiy webdan olingan chunklarga tayanadi.
- Manba topilmasa hallucination bo'lmaydi.
- Javob o'zbek tilida bo'ladi.
- Robot uchun juda uzun javob bermaydi.

### 4. Robot Pipeline Integratsiyasi

Vazifa:
- `main.py` va `main_rpi.py` ichiga knowledge intent qatlamini qo'shish.
- Movement commandlar birinchi ustuvorlikda qoladi.
- Universitetga oid savollar normal chat AI ga ketmasdan avval lokal RAG tizimidan o'tadi.
- Agar RAG javob topolmasa, kerak bo'lsa umumiy AI ga emas, "ma'lumot topilmadi" javobiga qaytadi.

Tartib:

```
1. Stop/cancel
2. Movement command
3. Face greeting
4. University knowledge question
5. Local RAG answer
6. Normal AI fallback
```

Natija:
- Robot universitet haqida rasmiy sayt asosida javob beradi.
- Universitetga oid savollarni oddiy AI taxminlariga tashlab yubormaydi.

Qabul mezoni:
- "Universitet manzili qayerda?", "Fakultetlar qanday?", "Qabul haqida ayt" kabi savollar lokal bazadan javob oladi.
- Javob topilmagan holatda robot to'qib chiqarmaydi.
- Mavjud voice, movement, face recognition funksiyalari buzilmaydi.

### 5. Update Va Maintenance

Vazifa:
- Knowledge bazani yangilash komandalarini qo'shish.
- Masalan:

```
python knowledge_crawler.py --crawl
python knowledge_index.py --rebuild
python knowledge_qa.py --test "Universitet qayerda joylashgan?"
```

- Hash orqali o'zgarmagan sahifalarni qayta embedding qilmaslik.
- READMEga foydalanish ko'rsatmasini qo'shish.

Natija:
- Universitet sayti yangilansa, baza qayta yig'iladi.
- Operator qaysi komandani ishlatishini aniq biladi.

Qabul mezoni:
- Baza 0 dan qayta qurilishi mumkin.
- Faqat o'zgargan sahifalarni yangilash mumkin.
- Test savollar orqali RAG sifati tekshiriladi.

## Minimal Konfiguratsiya

Kelajakda `.env.example` ga quyidagilar qo'shiladi:

```env
UNIVERSITY_KNOWLEDGE_ENABLED=true
UNIVERSITY_KNOWLEDGE_DIR=university_knowledge
UNIVERSITY_KNOWLEDGE_TOP_K=5
UNIVERSITY_KNOWLEDGE_MIN_SCORE=0.35
UNIVERSITY_KNOWLEDGE_ANSWER_LANGUAGE=uz
UNIVERSITY_KNOWLEDGE_NO_ANSWER_TEXT=Bu ma'lumot lokal universitet bazasida topilmadi.
```

## Muhim Qoidalar

- Universitetga oid javoblar faqat lokal knowledge bazaga asoslanadi.
- Robot bilmagan narsasini to'qib chiqarmaydi.
- Har bir chunk manba URL bilan saqlanadi.
- Rasmiy sayt tashqarisidagi sahifalar crawl qilinmaydi.
- Crawler saytga haddan tashqari ko'p so'rov yubormaydi.
- Mavjud robot funksiyalari buzilmaydi.

## Ish Tartibi

Bu fayldagi bosqichlardan chetga chiqilmaydi. Har bosqich tugaganda:

1. Kod compile tekshiruvidan o'tadi.
2. Kichik dry-run test qilinadi.
3. Qaysi fayllar o'zgargani yoziladi.
4. Keyingi bosqichga o'tiladi.

