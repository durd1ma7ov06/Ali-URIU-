# 🤖 ALI - HUMANOID ROBOT

**Urganch Innovatsion Universiteti uchun interaktiv robot yordamchi**

---

## 🎯 ROBOT HAQIDA

**Ali** - bu o'zbek tilida gaplashuvchi, yuz tanib salomlashadigan va jismoniy harakatlar qiladigan humanoid robot. U universitet haqida savollar berib, mehmonlarni kutib oladi.

### Asosiy Imkoniyatlar:
- ✅ **Ovozli Suhbat** - O'zbek tilida tabiiy suhbatlashadi
- ✅ **Yuz Tanish** - Tanish odamlarni eslab, shaxsiy salomlashadi
- ✅ **Jismoniy Harakatlar** - 7 servo motor (bosh + 6 qo'l)
- ✅ **Universitet Ma'lumotlari** - RAG tizimi orqali aniq javoblar
- ✅ **Vaqt/Sana** - Lokal vaqt zonasi (Asia/Tashkent)

---

## 🚀 TEZKOR ISHGA TUSHIRISH

### 1️⃣ Birinchi Marta (Kutubxonalarni o'rnatish):
```powershell
cd "c:\Users\Windows_11\Desktop\humanoid ali\humanoid robot"
.\INSTALL_DEPENDENCIES.bat
```
⏱ 5-10 daqiqa kutib turing

### 2️⃣ Hardware Test (Tavsiya etiladi):
```powershell
python TEST_HARDWARE.py
```

### 3️⃣ Robotni Ishga Tushirish:
```powershell
.\START_ROBOT.ps1
```

### 4️⃣ To'xtatish:
```
Ctrl+C
```

---

## 📁 MUHIM FAYLLAR

### Ishga Tushirish Skriptlari:
- `START_ROBOT.ps1` - PowerShell ishga tushirish (tavsiya)
- `START_ROBOT.bat` - CMD ishga tushirish
- `INSTALL_DEPENDENCIES.bat` - Kutubxonalarni o'rnatish
- `TEST_HARDWARE.py` - Hardware test

### Qo'llanmalar:
- `ISHGA_TUSHIRISH.md` - To'liq qo'llanma (bosqichma-bosqich)
- `QUICK_START.txt` - Qisqa yo'riqnoma
- `README.md` - Inglizcha qo'llanma
- `ESP32_UPLOAD_GUIDE.md` - ESP32 sketch yuklash

### Asosiy Kod:
- `main.py` - Asosiy dastur
- `ai_client.py` - AI provider client
- `robot_hardware.py` - Hardware boshqaruv
- `movement_commands.py` - Harakat parseri
- `knowledge_qa.py` - Universitet QA tizimi

### Sozlamalar:
- `.env` - Asosiy sozlamalar
- `requirements.txt` - Python kutubxonalar
- `face_data/` - Yuz tanish ma'lumotlari
- `esp32_face_servo/` - ESP32 sketch

---

## 🎤 BUYRUQLAR

### Harakat Buyruqlari:
```
"qo'l ko'tar"           → Qo'lni ko'taradi
"o'ng qo'l ko'tar"      → O'ng qo'lni ko'taradi
"chap qo'l ko'tar"      → Chap qo'lni ko'taradi
"tirsak buk"            → Tirsagini bukadi
"ko'krakka qo'y"        → Qo'lni ko'krakka qo'yadi
"salom ber"             → Qo'l silkitadi
"boshni chapga bur"     → Boshni chapga buradi
"boshni o'ngga bur"     → Boshni o'ngga buradi
```

### Universitet Savollari:
```
"Universitet qayerda joylashgan?"
"Qabul haqida ma'lumot bering"
"Fakultetlar haqida aytib bering"
"Rektor kim?"
"Kontrakt narxi qancha?"
```

### Umumiy Suhbat:
```
"Salom"                 → Salomlashadi
"Bugun qaysi kun?"      → Sanani aytadi
"Soat nechi?"           → Vaqtni aytadi
"Yordam kerak"          → Yordam taklif qiladi
"Xayr"                  → Xayrlashadi
```

### To'xtatish:
```
"stop" / "toxtat" / "to'xtat" / "bas"
```

---

## ⚙️ TEXNIK MA'LUMOTLAR

### Hardware:
- **Mikrokontroller**: ESP32
- **Servo Motorlar**: 7 ta (1 bosh + 6 qo'l)
- **Kamera**: USB kamera (yuz tanish uchun)
- **Mikrofon**: USB mikrofon (ovozni tanish)
- **Kolonka**: Audio chiqish

### Software:
- **Til**: Python 3.12
- **Platform**: Windows (asosiy), Linux/Raspberry Pi
- **AI Provider**: Google AI Studio (Gemini)
- **TTS**: Microsoft Edge TTS (uz-UZ-SardorNeural)
- **STT**: Google Speech Recognition (uz-UZ)
- **Yuz Tanish**: InsightFace + ArcFace embeddings
- **Bilim Bazasi**: RAG (Sentence-Transformers + SQLite)

### Hozirgi Sozlamalar:
- ✅ **ESP32 Port**: COM12 (CH340)
- ✅ **Kamera**: A4ech FHD 1080P PC Camera
- ✅ **Yuz Bazasi**: 12 odam, 30 embedding
- ✅ **AI Model**: gemini-3.1-flash-lite

---

## 🔧 MUAMMOLARNI HAL QILISH

### ESP32 topilmadi
```bash
# Tekshirish:
python -c "import serial.tools.list_ports; [print(p.device, p.description) for p in serial.tools.list_ports.comports()]"

# Yechim:
- USB kabelni qayta ulang
- CH340 driver o'rnating
- .env da ESP32_PORT ni to'g'rilang
```

### Mikrofon ishlamayapti
```bash
# Tekshirish:
python TEST_HARDWARE.py

# Yechim:
- Windows Settings → Privacy → Microphone → On
- Mikrofon ulanganini tekshiring
- .env da MICROPHONE_DEVICE_INDEX ni o'zgartiring
```

### Kamera ochilmadi
```bash
# Yechim:
- Zoom, Skype, Teams ni yoping
- Kamerani qayta ulang
- .env da CAMERA_INDEX=1 qilib ko'ring
```

### AI javob bermayapti
```bash
# Tekshirish:
python ai_client.py

# Yechim:
- .env da AI_API_KEY ni tekshiring
- Internet ulanishini tekshiring
```

### Servolar harakatlanmayapti
```bash
# Yechim:
- ESP32 ga sketch yuklang (ESP32_UPLOAD_GUIDE.md)
- Serial Monitor da test qiling (115200 baud)
- Quvvat manbai ulanganini tekshiring
```

---

## 📚 TO'LIQ QO'LLANMALAR

- **ISHGA_TUSHIRISH.md** - Bosqichma-bosqich to'liq qo'llanma
- **QUICK_START.txt** - Qisqa yo'riqnoma
- **ESP32_UPLOAD_GUIDE.md** - ESP32 sketch yuklash
- **README.md** - Inglizcha qo'llanma (original)

---

## 🎭 ALI NING SHAXSIYATI

```
Ism: Ali
Yosh: Yosh bola
Til: O'zbek (Latin)
Xarakter: Do'stona, qiziquvchan, ochiq
Maqsad: Urganch Innovatsion Universiteti haqida 
        ma'lumot berish va mehmonlarni kutib olish
```

---

## 📊 LOYIHA STATISTIKASI

- **Kod Satrlari**: ~5000+ (Python)
- **Servo Motorlar**: 7 ta
- **Yuz Tanish Aniqligi**: ~95%
- **Javob Vaqti**: 2-4 soniya
- **Qo'llab-quvvatlanadigan Odamlar**: Cheksiz
- **Universitet Ma'lumotlari**: 100+ sahifa

---

## 🌟 XUSUSIYATLAR

### Yuz Tanish:
- InsightFace + ArcFace (512-dimensional embeddings)
- SQLite baza (offline ishlaydi)
- Voting tizimi (barqaror tanish)
- Cooldown (qayta-qayta salomlashishdan saqlaydi)

### Harakat Tizimi:
- Anatomik to'g'ri harakatlar
- Smooth interpolatsiya
- O'zbek tilida ovozli buyruqlar
- AI planner (murakkab harakatlar uchun)

### Bilim Bazasi:
- RAG tizimi (Retrieval-Augmented Generation)
- Faqat lokal bazadan javob beradi
- Manba URL bilan
- Grounded QA (hech qachon taxmin qilmaydi)

---

## 🚀 KEYINGI QADAMLAR

1. **Birinchi Marta**: `INSTALL_DEPENDENCIES.bat` ni ishga tushiring
2. **ESP32 Sketch**: `ESP32_UPLOAD_GUIDE.md` ni o'qing
3. **Test**: `python TEST_HARDWARE.py`
4. **Ishga Tushirish**: `.\START_ROBOT.ps1`
5. **Suhbatlashing**: "Salom Ali!"

---

## 📞 YORDAM

Muammo bo'lsa:
1. `TEST_HARDWARE.py` ni ishga tushiring
2. `ISHGA_TUSHIRISH.md` ni o'qing
3. `.env` faylini tekshiring
4. Xato xabarlarini diqqat bilan o'qing

---

## 🎉 TAYYOR!

**Ali** sizni kutmoqda! 🤖✨

```
Ishga tushirish:
.\START_ROBOT.ps1

Suhbatlashish:
"Salom Ali!"
"Universitet haqida aytib ber"
"Qo'l ko'tar"
```

**Omad!** 🚀
