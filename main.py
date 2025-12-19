import telebot
import subprocess
import os

TOKEN = "8501827453:AAFCdbQt8NYLdRnx9Hm6FsW1GXQ7_qR_9YY"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "👋 Salom!\nInstagram / TikTok / YouTube link yuboring.")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text
    bot.reply_to(message, "⏳ Yuklab olinmoqda...")

    try:
        cmd = f'yt-dlp -o "video.%(ext)s" {url}'
        subprocess.run(cmd, shell=True)

        for file in os.listdir():
            if file.startswith("video."):
                with open(file, 'rb') as video:
                    bot.send_video(message.chat.id, video)
                os.remove(file)
                break
    except:
        bot.reply_to(message, "❌ Xatolik. Linkni tekshiring.")

bot.polling()
