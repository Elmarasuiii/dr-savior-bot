import telebot
from telebot import types

BOT_TOKEN = "8516126696:AAGEs2lwOVkbLNOd8BnVAGIwyRMqnHtqRqg"

bot = telebot.TeleBot(BOT_TOKEN)

# ================= START =================
@bot.message_handler(commands=['start'])
def start(message):
    text = (
        "سلام عليكم، أنا عبدالرحمن 👋🏻\n\n"
        "كلية الطب مش سهلة، وأنا عارف ده كويس من تجربتي 🫣\n"
        "البوت ده اتعمل لأن رحلتي كانت صعبة، ومش عايز رحلتك تبقى أصعب 🌚\n\n"
        "لو فاتتك حاجة، حسيت إنك تايه، أو محتاج تفهم أي محاضرة\n"
        "أنا هنا معاك 💪🏻\n"
        "اختار اللي أنت محتاجه،\n"
        "و تعالى نكمل الطريق سوا 🔴⚫️"
    )

    markup = types.InlineKeyboardMarkup()
    markup.row(types.InlineKeyboardButton("📚 اختار المادة", callback_data='subjects'))
    markup.row(types.InlineKeyboardButton("📺 قناة اليوتيوب", url='https://www.youtube.com/@DrSavior'))
    markup.row(types.InlineKeyboardButton("📢 قناة التليجرام", url='https://t.me/doctor_savior'))
    markup.row(types.InlineKeyboardButton("🆘 محتاج مساعدة؟ 🤔", callback_data='help'))
    markup.row(types.InlineKeyboardButton("ℹ️ عن Dr. Savior", callback_data='about'))

    bot.send_message(message.chat.id, text, reply_markup=markup)

# ================= CALLBACK HANDLER =================
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    try:
        bot.answer_callback_query(call.id)
    except:
        pass

    if call.data == 'main':
        start(call.message)
    elif call.data == 'subjects':
        show_subjects(call.message)
    elif call.data == 'internal':
        show_internal(call.message)
    elif call.data == 'surgery':
        show_surgery(call.message)
    elif call.data == 'pediatrics':
        show_pediatrics(call.message)
    elif call.data == 'forensic':
        show_forensic(call.message)
    elif call.data == 'family':
        show_family(call.message)
    elif call.data == 'help':
        show_help(call.message)
    elif call.data == 'about':
        show_about(call.message)

# ================= SUBJECTS =================
def show_subjects(message):
    text = "📚 اختار المادة اللي محتاجها:"

    markup = types.InlineKeyboardMarkup()
    markup.row(types.InlineKeyboardButton("🩺 Internal Medicine", callback_data='internal'))
    markup.row(types.InlineKeyboardButton("🔪 Surgery", callback_data='surgery'))
    markup.row(types.InlineKeyboardButton("🧸 Pediatrics", callback_data='pediatrics'))
    markup.row(types.InlineKeyboardButton("☠️ Forensic & Toxicology", callback_data='forensic'))
    markup.row(types.InlineKeyboardButton("🥼 Family Medicine", callback_data='family'))
    markup.row(types.InlineKeyboardButton("🔙 القائمة الرئيسية", callback_data='main'))

    bot.edit_message_text(text, message.chat.id, message.message_id, reply_markup=markup)

# ================= PEDIATRICS =================
def show_pediatrics(message):
    text = "🧸 Pediatrics\n\nاختار الموضوع إلي أنت حابه 👶"

    markup = types.InlineKeyboardMarkup()
    markup.row(
        types.InlineKeyboardButton("🌱 Growth & Dev", url='https://t.me/doctor_savior/184'),
        types.InlineKeyboardButton("🍼 Nutrition", url='https://t.me/doctor_savior/185')
    )
    markup.row(
        types.InlineKeyboardButton("🤒 Infections", url='https://t.me/doctor_savior/186'),
        types.InlineKeyboardButton("🫀 Cardiology", url='https://t.me/doctor_savior/187')
    )
    markup.row(
        types.InlineKeyboardButton("🦴 Rheumatology", url='https://t.me/doctor_savior/188'),
        types.InlineKeyboardButton("🫁 Respiratory", url='https://t.me/doctor_savior/189')
    )
    markup.row(
        types.InlineKeyboardButton("🩸 Hematology", url='https://t.me/doctor_savior/190'),
        types.InlineKeyboardButton("😴 GIT", url='https://t.me/doctor_savior/191')
    )
    markup.row(
        types.InlineKeyboardButton("🧠 CNS", url='https://t.me/doctor_savior/192'),
        types.InlineKeyboardButton("💧 Nephrology", url='https://t.me/doctor_savior/193')
    )
    markup.row(types.InlineKeyboardButton("📘 الملخصات", url='https://t.me/doctor_savior'))
    markup.row(types.InlineKeyboardButton("🔙 رجوع", callback_data='subjects'))

    bot.edit_message_text(text, message.chat.id, message.message_id, reply_markup=markup)

# ================= HELP =================
def show_help(message):
    text = (
        "🆘 محتاج مساعدة؟\n\n"
        "تقدر تتواصل معايا في أي وقت من هنا:\n"
        "👉 @vozn6\n\n"
        "ولو عندك أي feedback أو اقتراح، متترددش إنك تبعت لي! ❤️\n\n"
        "متنساش تتابعني:\n"
        "📺 YouTube\n"
        "📢 Telegram Channel"
    )

    markup = types.InlineKeyboardMarkup()
    markup.row(types.InlineKeyboardButton("📩 تواصل معايا", url='https://t.me/vozn6'))
    markup.row(types.InlineKeyboardButton("🔙 القائمة الرئيسية", callback_data='main'))

    bot.edit_message_text(text, message.chat.id, message.message_id, reply_markup=markup)

# ================= ABOUT =================
def show_about(message):
    text = (
        "ℹ️ عن Dr. Savior\n\n"
        "كلية الطب صعبة بس إنت مش لوحدك 💪🏻\n\n"
        "مشروع شخصي عشان أساعد زمايلي في كليات الطب بمحتوى مميز\n\n"
        "🎯 الهدف:\n"
        "إن تلاقي كل المحاضرات و التسجيلات في مكان واحد منظم\n\n"
        "📚 المحتوى:\n"
        "- محاضرات وفيديوهات\n"
        "- ملفات PDF\n"
        "- مراجعات للفاينل\n"
        "- OSCE stations\n\n"
        "💪 رسالتي:\n"
        "خليني أساعدك تجربتك في الكلية تكون أسهل! ❤️"
    )

    markup = types.InlineKeyboardMarkup()
    markup.row(types.InlineKeyboardButton("🔙 القائمة الرئيسية", callback_data='main'))

    bot.edit_message_text(text, message.chat.id, message.message_id, reply_markup=markup)

# ================= RUN =================
if __name__ == '__main__':
    print("🔴⚫️ Dr. Savior Bot is running...")
    bot.infinity_polling()