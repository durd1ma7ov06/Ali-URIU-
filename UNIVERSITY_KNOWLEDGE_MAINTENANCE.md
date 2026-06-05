# Universitet Knowledge — Maintenance qo'llanmasi

Ushbu hujjat robotning **lokal universitet bilim bazasini** xavfsiz va
takrorlanadigan tarzda yangilab turish uchun yo'riqnoma. Robotning ovoz,
harakat, yuz tanish va ESP32 mantig'iga **bu jarayon hech qanday ta'sir
qilmaydi** — biz faqat universitet sayti bilan ishlaymiz.

---

## 1. Tizim qisqacha

Universitet QA tizimi uch qatlamdan iborat:

| Bosqich | Modul | Vazifa |
|--|--|--|
| 1 | `knowledge_crawler.py` | Rasmiy saytdan sahifalarni yuklab oladi va tozalangan matnni saqlaydi |
| 2 | `knowledge_index.py`   | Sahifalarni chunklarga ajratadi va lokal embedding indexini quradi |
| 3 | `knowledge_qa.py`      | O'zbek tilidagi savolga **faqat lokal kontekst** asosida grounded javob beradi |
| 4 | `main.py` / `main_rpi.py` | Universitetga oid savollarni ushbu bazaga yo'naltiradi |
| 5 | `knowledge_maintenance.py` | Bilim bazasini xavfsiz yangilash uchun CLI |

### Asosiy fayllar va papkalar

```
university_knowledge/
  sources.yaml              ← MANUAL EDIT QILINADIGAN YAGONA fayl
  raw_pages.jsonl           ← crawl natijalari (avtomatik)
  chunks.jsonl              ← chunking natijalari (avtomatik)
  knowledge.sqlite          ← documents + chunks + crawl_log + index_meta
  vector_index/             ← embedding yoki TF-IDF index fayllari (avtomatik)
```

`sources.yaml` — tizimning **yagona qo'lda tahrir qilinadigan fayli**.
Boshqa hamma narsa (`raw_pages.jsonl`, `chunks.jsonl`, `knowledge.sqlite`,
`vector_index/`) avtomatik yaratiladi va kerak bo'lsa o'chirib, qayta
qurib qo'yilishi mumkin.

---

## 2. Windows uchun qaysi Python ishlatish

Loyiha venv `Python 3.12.10` da. Doim **venv ichidagi** interpreterni
ishlating, tizim Python emas:

```powershell
# Loyiha papkasiga kiring
cd "E:\Codex\humanoid robot111\humanoid robot"

# Universal — har qanday komandadan oldin ishlatiladi
$env:PYTHONIOENCODING = "utf-8"

# To'g'ri Python — har doim shu yo'lni ishlating
.\venv312\Scripts\python.exe knowledge_maintenance.py --status
```

> Eslatma: PowerShell oynasida kirill / o'zbek apostrof harflar mojibake
> ko'rinishi mumkin — bu faqat konsol ko'rinishi. SQLite va JSONL
> fayllarda matnlar **toza UTF-8** holida saqlanadi.

---

## 3. CLI komandalar

`knowledge_maintenance.py` quyidagi komandalarni qabul qiladi:

### Holatni ko'rish

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --status
```

Quyidagilarni chiqaradi:

- crawl qilingan hujjatlar soni
- chunklar soni
- joriy index backend (`embedding` yoki `tfidf`)
- oxirgi crawl vaqti
- oxirgi index qurilgan vaqti
- `sources.yaml` ichidagi domen va start URL
- har bir kerakli fayl mavjudligi

### To'liq yangilash (eng ko'p ishlatiladigan)

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --update
```

Bu uchta qadamni ketma-ket bajaradi:

1. `knowledge_crawler.crawl()` — yangi sahifalarni yuklab oladi
2. `knowledge_index.rebuild_all()` — chunk va indexni qayta quradi
3. `step_smoke_tests()` — kichik test savollarini yuborib javoblarni ko'rsatadi

Mavjud ma'lumotlar **o'chirilmaydi**, faqat yangilari qo'shiladi va
indexning yangi versiyasi quriladi (idempotent).

### Crawl uchun sahifa chegarasi

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --update --max-pages 50
```

`sources.yaml` dagi `max_pages` qiymatini o'zgartirmasdan, faqat shu
yugurish uchun limitni belgilaydi.

### Faqat crawl

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --crawl-only --max-pages 30
```

Faqat saytdan ma'lumot yig'adi. Index qayta qurilmaydi — keyinroq
`--index-only` chaqirish kerak bo'ladi.

### Faqat indexni qayta qurish

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --index-only
```

Documents jadvali o'zgartirilmaydi. Faqat chunklar va vector_index
qayta quriladi. `sentence-transformers` o'rnatilmagan bo'lsa avtomatik
TF-IDF backendiga tushadi.

### Faqat smoke testlar

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --test-only
```

3 ta sinov savol yuboradi va javob, engine (`ai`/`extractive`/`none`),
sabab va manbalar ro'yxatini ko'rsatadi. Bu komanda hech qachon
crawl yoki index qurmaydi.

### To'liq toza qayta qurish (dastlabki holat)

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --update --reset
```

`--reset` parametri **faqat** crawler holatiga ta'sir qiladi: avvalgi
`raw_pages.jsonl` o'chiriladi, `documents` va `crawl_log` jadvallari
tozalanadi va keyin yangidan crawl bo'ladi. Index keyin `rebuild_all`
chaqirig'i orqali to'liq qayta quriladi.

> ⚠ `--reset` ni faqat haqiqatan kerak bo'lsa ishlating. Odatdagi
> yangilashlar uchun shunchaki `--update` yetarli.

---

## 4. Qachon yangilash kerak

| Vaziyat | Tavsiya |
|--|--|
| Universitet sayti yangi bo'lim qo'shdi | `--update` (yangi sahifalar qo'shiladi) |
| Sayt strukturasi sezilarli o'zgardi | `--update --reset` (toza qayta qurish) |
| `sources.yaml` o'zgardi | `--update --reset` |
| `sentence-transformers` versiyasi yangilandi | `--index-only` |
| Faqat sinab ko'rish | `--test-only` |

Standart ish davrida har **2-4 haftada bir marta** `--update` yetarli.

---

## 5. Muammolarni tuzatish (troubleshooting)

### "No module named sentence_transformers"

```powershell
.\venv312\Scripts\python.exe -m pip install sentence-transformers
```

Agar o'rnatib bo'lmasa: `knowledge_index.py` avtomatik TF-IDF
fallback'iga tushadi va ishlashda davom etadi. Qidiruv sifati biroz
pasayadi, lekin tizim ishlamay qolmaydi.

### Hech qanday javob topilmayapti

`--status` chiqarishda hujjatlar soni 0 bo'lsa:

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --update
```

Agar hujjatlar bor lekin `--test-only` 0/3 desa:

- `sources.yaml` dagi `start_urls` to'g'ri ekanligini tekshiring
- Sayt javob bermayotgan bo'lishi mumkin (timeout)
- `UNIVERSITY_KNOWLEDGE_MIN_SCORE` ni `.env` da pasaytirib ko'ring (masalan `0.20`)

### Sayt o'zgargan / yangi sahifalar paydo bo'lgan

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --update --reset
```

Bu eski crawl natijalarini tozalab, toza yangi nusxa oladi.

### OpenRouter / API mavjud emas

`knowledge_qa.py` AI ishlamasa avtomatik **extractive** rejimga o'tadi —
eng mos chunkning matnini qisqartirib qaytaradi. AI ni butunlay
o'chirmoqchi bo'lsangiz `.env` da:

```env
UNIVERSITY_KNOWLEDGE_USE_AI=false
```

### Index yo'q yoki shikastlangan

```powershell
.\venv312\Scripts\python.exe knowledge_maintenance.py --index-only
```

Bu `vector_index/` papkasini tozalab, `documents` jadvalidan toza
indexni qayta quradi. Crawl-ga tegmaydi.

### `knowledge.sqlite is locked`

Boshqa biror jarayon bazani ochiq tutyapti. Robotning asosiy jarayonini
to'xtating, keyin maintenance komandasini qayta yuboring.

---

## 6. Manual ravishda **NIMA TAHRIR QILMASLIK** kerak

Quyidagi fayllar avtomatik fayllar — ularga qo'l urmang:

- `university_knowledge/raw_pages.jsonl`
- `university_knowledge/chunks.jsonl`
- `university_knowledge/knowledge.sqlite`
- `university_knowledge/vector_index/` ichidagi har qanday fayl

Bularni o'zgartirsangiz crawler/indexer keyingi yugurishda tushunmay
qolishi yoki sifati pasayishi mumkin.

**Tahrir qilish mumkin bo'lgan yagona fayl:** `sources.yaml`.

---

## 7. Tasdiqlash misoli

To'g'ri o'rnatishni tekshirish ketma-ketligi:

```powershell
# 1. Holat
.\venv312\Scripts\python.exe knowledge_maintenance.py --status

# 2. Sinov savollar
.\venv312\Scripts\python.exe knowledge_maintenance.py --test-only

# 3. Kichik update
.\venv312\Scripts\python.exe knowledge_maintenance.py --update --max-pages 10
```

Birinchi yugurish embedding modelini diskdan yuklaydi (~120 MB), keyingi
yugurishlar tezroq bo'ladi.

---

## 8. Robot kodi bilan aloqasi

`knowledge_maintenance.py` quyidagilarni **hech qachon** o'zgartirmaydi:

- ESP32 protokoli (`HEAD:`, `ARMS:`, `HOME`)
- `movement_commands.py`, `pipeline_core.py`
- Yuz tanish (`face_recognition_db.py`, `robot_hardware.py`)
- `main.py` / `main_rpi.py` runtime mantig'i

U faqat `university_knowledge/` papkasi va Stage 1-3 modullari ustida
ishlaydi. Robot ishlab turgan paytda `--update` ishlatilmasligi tavsiya
etiladi (SQLite locking xatolaridan saqlanish uchun).
