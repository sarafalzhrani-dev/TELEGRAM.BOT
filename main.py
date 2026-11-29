import os
import re
import sys
import time

import telebot

TOKEN = os.environ.get("9118083965:AAEwBG1YGoFPalW5TEF9lqkr7VeVvxhZGA4")
if not TOKEN:
    sys.exit("BOT_TOKEN environment variable is not set")

bot = telebot.TeleBot(TOKEN)
BASE = os.path.dirname(os.path.abspath(__file__))


def find_file(name):
    # Repo files are named like ANN.pdf.pdf; also accept ANN.pdf
    for candidate in (f"{name}.pdf", f"{name}.pdf.pdf"):
        path = os.path.join(BASE, candidate)
        if os.path.exists(path) and os.path.getsize(path) > 0:
            return path
    return None


SUBJECTS = [
    ("ANN", r"ann|الشبكات العصبية|artificial neural"),
    ("CNN", r"cnn|الالتفافية|convolution"),
    ("RNN", r"rnn|المتكررة|lstm|gru"),
    ("NLP", r"nlp|معالجة اللغة|لغة طبيعية|natural language"),
]


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, """
🎓 أهلاً بك في بوت ملخصات الجامعة

المواد المتوفرة:

✅ ANN
✅ CNN
✅ RNN
✅ NLP

أرسل اسم المادة للحصول على الملخص.
""")


@bot.message_handler(func=lambda message: True)
def search(message):
    text = (message.text or "").lower()
    for name, pattern in SUBJECTS:
        if re.search(pattern, text):
            path = find_file(name)
            if path:
                with open(path, "rb") as f:
                    bot.send_document(message.chat.id, f, caption=f"ملخص {name}")
            else:
                bot.reply_to(message, f"⚠️ ملف {name} غير موجود حالياً في السيرفر.")
            return
    bot.reply_to(message, "⚠️ المادة غير متوفرة. الرجاء الاختيار من المواد المتوفرة:\n\n• ANN\n• CNN\n• RNN\n• NLP")


if __name__ == "__main__":
    bot.remove_webhook()
    print("Bot started", flush=True)
    while True:
        try:
            bot.infinity_polling(skip_pending=True, timeout=60, long_polling_timeout=60)
        except Exception as e:
            print(f"Connection error: {e}; retrying in 15s", flush=True)
            time.sleep(15)
