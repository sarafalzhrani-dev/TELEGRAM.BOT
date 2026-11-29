import time
import sys
import os
import re
import telebot

# ==================================
# 1. تهيئة البوت وتعيين الـ TOKEN
# ==================================
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    sys.exit("BOT_TOKEN is not set")
bot = telebot.TeleBot(TOKEN)

# ==================================
# 2. تحديد أسماء ملفات الملخصات والتحقق منها
# ==================================
ANN_FILE = "ANN.pdf"
CNN_FILE = "CNN.pdf"
RNN_FILE = "RNN.pdf"
NLP_FILE = "NLP.pdf"

def file_ok(path):
    return os.path.exists(path) and os.path.getsize(path) > 0

# ==================================
# 3. إعدادات الردود والمعالجات (Handlers)
# ==================================
@bot.message_handler(commands=['start'])
def start(message):
    text = """
🎓 أهلاً بك في بوت ملخصات الجامعة

المواد المتوفرة:

✅ ANN
✅ CNN
✅ RNN
✅ NLP

أرسل اسم المادة للحصول على الملخص.
"""
    bot.reply_to(message, text)

@bot.message_handler(func=lambda message: True)
def search(message):
    text = message.text.lower()

    # ANN
    if re.search(r'ann|الشبكات العصبية|artificial neural', text):
        if file_ok(ANN_FILE):
            with open(ANN_FILE, "rb") as file:
                bot.send_document(message.chat.id, file, caption="ملخص ANN")
        else:
            bot.reply_to(message, "⚠️ ملف ANN غير موجود حالياً في السيرفر.")

    # CNN
    elif re.search(r'cnn|الالتفافية|convolution', text):
        if file_ok(CNN_FILE):
            with open(CNN_FILE, "rb") as file:
                bot.send_document(message.chat.id, file, caption="ملخص CNN")
        else:
            bot.reply_to(message, "⚠️ ملف CNN غير موجود حالياً في السيرفر.")

    # RNN
    elif re.search(r'rnn|المتكررة|lstm|gru', text):
        if file_ok(RNN_FILE):
            with open(RNN_FILE, "rb") as file:
                bot.send_document(message.chat.id, file, caption="ملخص RNN")
        else:
            bot.reply_to(message, "⚠️ ملف RNN غير موجود حالياً في السيرفر.")

    # NLP
    elif re.search(r'nlp|معالجة اللغة|لغة طبيعية|natural language', text):
        if file_ok(NLP_FILE):
            with open(NLP_FILE, "rb") as file:
                bot.send_document(message.chat.id, file, caption="ملخص NLP")
        else:
            bot.reply_to(message, "⚠️ ملف NLP غير موجود حالياً في السيرفر.")

    else:
        bot.reply_to(message, "⚠️ المادة غير متوفرة. الرجاء الاختيار من المواد المتوفرة:\n\n• ANN\n• CNN\n• RNN\n• NLP")

# ==================================
# 4. حذف الويب هوك وتشغيل البوت بشكل آمن
# ==================================
print("🔄 جاري الاتصال بتيليجرام وتهيئة الخادم...")
try:
    bot.remove_webhook()
    print("✅ تم حذف Webhook بنجاح وبدء تفعيل البوت.")
except Exception as e:
    print(f"⚠️ تنبيه عند تصفير الويب هوك: {e}")

print("🚀 البوت نشط الآن بنجاح ومستعد لاستقبال الرسائل على تيليجرام!")

while True:
    try:
        bot.infinity_polling(skip_pending=True, timeout=60, long_polling_timeout=60)
    except Exception as e:
        print(f"❌ حدث انقطاع مؤقت في الاتصال: {e}")
        print("⏳ سيتم إعادة الاتصال تلقائياً بعد 15 ثانية...")
        time.sleep(15)