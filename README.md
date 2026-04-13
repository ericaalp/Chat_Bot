# Telegram Auto-Reply Userbot

Telethon asosida Telegram akkauntingizga kelgan shaxsiy xabarlarga avtomatik javob beruvchi userbot.

## Xususiyatlari
- Faqat shaxsiy chatlarga javob beradi (guruh/kanal emas)
- Botlarga javob bermaydi
- Har bir foydalanuvchiga kuniga **bir marta** javob beradi (`replied_today.json`)

## Lokal ishga tushirish

```bash
python -m venv venv
venv/Scripts/activate      # Windows
source venv/bin/activate   # Linux/Mac

pip install -r requirements.txt
cp .env.example .env        # keyin .env ichini to'ldiring
python main.py
```

Birinchi ishga tushganda telefon raqam + Telegramga kelgan kodni so'raydi. Keyin `my_session.session` fayli yaratiladi.

## Env o'zgaruvchilar

| Kalit | Tavsif |
|---|---|
| `API_ID` | my.telegram.org dan olinadi |
| `API_HASH` | my.telegram.org dan olinadi |
| `SESSION_NAME` | session fayl nomi (default: `my_session`) |

## Serverga joylash

### Railway / Render
1. Reponi GitHub ga push qiling
2. Railway/Render da yangi loyiha → GitHub repodan import
3. Environment Variables bo'limiga `API_ID`, `API_HASH` kiriting
4. Deploy bosiladi — Dockerfile avtomatik ishlaydi

### Muhim: session faylini tayyorlash
Server telefon kodini kiritolmaydi. Avval lokal `python main.py` ishlatib `my_session.session` faylini yarating, so'ng uni repoga **qo'shmasdan** serverga qo'lda yuklang (yoki Railway Volume / Render Disk ishlatib persist qiling).

## Fayllar
- `main.py` — asosiy kod
- `requirements.txt` — kutubxonalar
- `Dockerfile` — Docker image
- `Procfile` — Heroku/Railway uchun
- `railway.json` — Railway konfiguratsiyasi
- `.env.example` — env namuna
