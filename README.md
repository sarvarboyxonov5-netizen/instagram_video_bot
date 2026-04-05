# Instagram Video Yuklovchi Bot

Bu bot Instagram Reels va Post videolarini yuklab olish uchun mo'ljallangan.

## 📋 Talablar

- Python 3.7+
- Telegram Bot Token ([@BotFather](https://t.me/BotFather) dan oling)
- RapidAPI Key (ixtiyoriy, [RapidAPI](https://rapidapi.com) dan ro'yxatdan o'ting)

## 🚀 O'rnatish

### 1. Dependencies'larni o'rnatish:

```bash
pip install -r requirements.txt
```

### 2. Bot tokenini sozlash:

`main.py` faylini oching va quyidagi qatorlarni o'zgartiring:

```python
BOT_TOKEN = "SIZNING_BOT_TOKENINGIZ"  # @BotFather dan olgan tokeningiz
```

Agar RapidAPI ishlatmoqchi bo'lsangiz:

```python
API_HEADERS = {
    "x-rapidapi-key": "SIZNING_RAPIDAPI_KEYINGIZ",
    "x-rapidapi-host": "media-downloader5.p.rapidapi.com"
}
```

### 3. Botni ishga tushirish:

```bash
python main.py
```

## 📱 Qanday ishlatish?

1. Telegram'da [@BotFather](https://t.me/BotFather) ga murojaat qilib yangi bot yarating
2. Bot tokenni `main.py` ga yozing
3. Botni ishga tushiring
4. Telegram'da botingizga `/start` bosing
5. Instagram video linkini yuboring

## 🔧 Xususiyatlar

- ✅ Instagram Reels videolarini yuklash
- ✅ Instagram Post videolarini yuklash
- ✅ Instagram TV videolarini yuklash
- ✅ Noto'g'ri linklarni tekshirish
- ✅ Foydalanuvchi do'stona interfeys
- ✅ O'zbek tilida qo'llab-quvvatlash

## ⚠️ Muhim eslatmalar

- Maxfiy (private) profillardagi videolarni yuklab bo'lmaydi
- API cheklovlari bo'lishi mumkin
- RapidAPI key bepul versiyada oyiga ma'lum miqdorda so'rov bilan cheklangan

## 🛠 Muammolar

Agar bot ishlamasa:

1. Bot tokenni tekshiring
2. Internet aloqasini tekshiring
3. API key muddatini tekshiring
4. Instagram link to'g'riligini tekshiring

## 📄 Litsenziya

MIT License - Erkin foydalanishingiz mumkin.
