import telebot
import re
import os
import requests
from telebot import types

# --- Bot Token (o'zingiznikini shu joyga yozing) ---
BOT_TOKEN = "SIZNING_BOT_TOKENINGIZ"
bot = telebot.TeleBot(BOT_TOKEN)

# --- Instagram API ( RapidAPI yoki boshqa xizmat ) ---
# Bepul variant: https://rapidapi.com/omarmhaimdat/api/media-downloader5
API_URL = "https://media-downloader5.p.rapidapi.com/instagram"
API_HEADERS = {
    "x-rapidapi-key": "SIZNING_RAPIDAPI_KEYINGIZ",
    "x-rapidapi-host": "media-downloader5.p.rapidapi.com"
}

# --- Start buyrug'i ---
@bot.message_handler(commands=['start'])
def start_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("📲 Qanday ishlatish?")
    markup.add(btn1)
    
    bot.send_message(
        message.chat.id,
        "👋 *Salom! Men Instagram Video Yuklovchi Botman!*\n\n"
        "🎥 Menga Instagram Reels yoki Post linkini yuboring,\n"
        "men sizga videoni yuklab beraman!\n\n"
        "📌 *Qo'llab-quvvatlanadigan linklar:*\n"
        "- instagram.com/reel/...\n"
        "- instagram.com/p/...\n"
        "- instagram.com/tv/...",
        reply_markup=markup,
        parse_mode="Markdown"
    )

# --- Info tugmasi ---
@bot.message_handler(func=lambda message: message.text == "📲 Qanday ishlatish?")
def info_message(message):
    bot.send_message(
        message.chat.id, 
        "📎 *Qanday foydalanish:*\n\n"
        "1️⃣ Instagram ilovasidan video linkini nusxalang\n"
        "2️⃣ Menga shu linkni yuboring\n"
        "3️⃣ Men videoni yuklab olaman va sizga yuboraman\n\n"
        "*Misol:*\n"
        "https://www.instagram.com/reel/C1234567890/",
        parse_mode="Markdown"
    )

# --- Link tekshirish va video yuklash ---
@bot.message_handler(func=lambda message: 'instagram.com' in message.text.lower())
def download_instagram_video(message):
    url = message.text.strip()
    
    # Link formatini tekshirish
    if not re.match(r'https?://(www\.)?instagram\.com/(reel|p|tv)/', url):
        bot.send_message(
            message.chat.id, 
            "❌ *Noto'g'ri link!*\n\n"
            "Iltimos, Instagram Reels yoki Post linkini yuboring.\n"
            "Misol: https://www.instagram.com/reel/XXXXXX",
            parse_mode="Markdown"
        )
        return
    
    # Yuklanmoqda xabari
    msg = bot.send_message(message.chat.id, "⏳ _Videoni yuklab olayapman, biroz kuting..._", parse_mode="Markdown")
    
    try:
        # 1-usul: RapidAPI orqali
        querystring = {"url": url}
        response = requests.get(API_URL, headers=API_HEADERS, params=querystring, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            
            # Video URL ni topish
            video_url = None
            if 'video' in data and len(data['video']) > 0:
                video_url = data['video'][0].get('url')
            elif 'video_url' in data:
                video_url = data['video_url']
            
            if video_url:
                # Videoni yuklab olish
                video_response = requests.get(video_url, timeout=30)
                filename = f"instagram_video_{message.message_id}.mp4"
                
                with open(filename, "wb") as f:
                    f.write(video_response.content)
                
                # Xabarni o'chirish va videoni yuborish
                bot.delete_message(message.chat.id, msg.message_id)
                
                # Video bilan birga caption
                caption = "🎬 *Instagram Video*\n\n📥 @InstagramDownloaderBot orqali yuklandi"
                
                with open(filename, "rb") as video_file:
                    bot.send_video(
                        message.chat.id, 
                        video_file, 
                        caption=caption,
                        parse_mode="Markdown"
                    )
                
                # Faylni o'chirish
                os.remove(filename)
                return
        
        # 2-usul: Alternative API (agar birinchisi ishlamasa)
        alt_api_url = f"https://api.rapidapi.com/instagram/downloader?url={url}"
        alt_response = requests.get(alt_api_url, timeout=30)
        
        if alt_response.status_code == 200:
            alt_data = alt_response.json()
            if 'video' in alt_data:
                video_url = alt_data['video']
                video_response = requests.get(video_url, timeout=30)
                filename = f"instagram_video_{message.message_id}.mp4"
                
                with open(filename, "wb") as f:
                    f.write(video_response.content)
                
                bot.delete_message(message.chat.id, msg.message_id)
                
                with open(filename, "rb") as video_file:
                    bot.send_video(message.chat.id, video_file)
                
                os.remove(filename)
                return
        
        # Agar hech qaysi API ishlamasa
        bot.edit_message_text(
            "⚠️ *Kechirasiz!*\n\n"
            "Videoni yuklab bo'lmadi. Sabablari:\n"
            "• Link noto'g'ri yoki o'chirilgan\n"
            "• Hisob maxfiy (private)\n"
            "• API cheklovlari\n\n"
            "Boshqa linkni urinib ko'ring!",
            chat_id=message.chat.id, 
            message_id=msg.message_id,
            parse_mode="Markdown"
        )
        
    except Exception as e:
        bot.edit_message_text(
            f"⚠️ *Xatolik yuz berdi!*\n\n"
            f"Tafsilotlar: `{str(e)[:100]}`\n\n"
            "Iltimos, keyinroq qayta urinib ko'ring.",
            chat_id=message.chat.id, 
            message_id=msg.message_id,
            parse_mode="Markdown"
        )

# --- Boshqa xabarlar uchun ---
@bot.message_handler(func=lambda message: True)
def other_messages(message):
    bot.send_message(
        message.chat.id,
        "🤔 Men faqat Instagram linklarini tushunaman!\n\n"
        "Iltimos, instagram.com saytidan video linkini yuboring.\n"
        "Yoki /start tugmasini bosing."
    )

# --- Botni ishga tushirish ---
if __name__ == "__main__":
    print("✅ Instagram Video Yuklovchi Bot ishga tushdi!")
    print("📱 Bot ishlayapti...")
    bot.infinity_polling(timeout=30, long_polling_timeout=10)
