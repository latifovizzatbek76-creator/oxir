import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, ConversationHandler, ContextTypes, filters

BOT_TOKEN = "8903200186:AAGsNJtJI25sq7kjTFWXZqlYn9pQyBZ3Vp8"
ADMIN_ID  = -5230476694

logging.basicConfig(format="%(asctime)s | %(levelname)s | %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

LINE = "\u2501" * 19

A_FIO, A_LIC, A_EXP, A_DIR, A_REG, A_DIST, A_PHONE, A_USER, A_ONLINE, A_WORK, A_BIO = range(11)
F_FIO, F_PHONE, F_REGION, F_DIRECTION, F_TIME, F_PROBLEM = range(11, 17)

YONALISHLAR = ReplyKeyboardMarkup([
    ["Jinoyat huquqi", "Mamuriiy huquq"],
    ["Fuqarolik huquqi", "Oilaviy huquq"],
    ["Mehnat huquqi", "Iqtisodiy huquq"],
    ["Korporativ huquq", "Soliq huquqi"],
    ["Bank va kredit", "Uy-joy va kadastr"],
    ["Yer masalalari", "Migratsiya va fuqarolik"],
    ["Shartnomalar", "Sud ishlari"],
    ["Ijro ishi", "Meros masalalari"],
    ["Sugurta masalalari", "Biznes va tadbirkorlik"],
    ["Intellektual mulk", "IT va raqamli huquq"],
    ["Arbitration / Mediatsiya", "Boshqa"],
], resize_keyboard=True, one_time_keyboard=True)

LOYIHA = (
    LINE + "\n\n"
    "\u2696\ufe0f Adolat Online\n"
    "ISHONCH PRIME MChJ tomonidan ishlab chiqilayotgan LegalTech platforma.\n\n"
    "\U0001f3e2 MChJ: ISHONCH PRIME MChJ\n"
    "\U0001f464 Asoschi: Abdaliyev Shermat Mamadaliyevich\n"
    "\U0001f464 Direktor: Rahimova Nargiza Otaxonovna\n\n"
    + LINE + "\n\n"
    "\U0001f3af PLATFORMA MAQSADI\n\n"
    "- Fuqarolarga huquqiy axborot berish\n"
    "- Murojaatlarni qabul qilish\n"
    "- Advokatlarga yonaltirish\n"
    "- Raqamli huquqiy muhit yaratish\n\n"
    + LINE + "\n\n"
    "\u2696\ufe0f PLATFORMA QANDAY ISHLAYDI\n\n"
    "Fuqaro va advokat ortasida qonuniy raqamli vositachilik.\n\n"
    "Advokat mustaqil faoliyat yuritadi.\n"
    "Xizmat narxini advokatning ozi belgilaydi.\n"
    "Platforma komissiya asosida ishlaydi.\n\n"
    + LINE + "\n\n"
    "\U0001f54c SHARIAT MUVOFIQLIGI\n\n"
    "Musulmonlar idorasi Fatvo markazining rasmiy xatiga kora,\n"
    "platforma shariatga muvofiq va joiz deb topilgan.\n\n"
    + LINE + "\n\n"
    "\U0001f680 HOZIRGI HOLAT: MVP test bosqichi\n\n"
    + LINE + "\n\n"
    "\U0001f4e9 ALOQA: @Adolat_Onlain_Uz"
)

def main_menu():
    return ReplyKeyboardMarkup(
        [
            [KeyboardButton("\U0001f4dc Loyiha haqida")],
            [KeyboardButton("\U0001f9d1 Fuqaro - Murojaat qilish")],
            [KeyboardButton("\u2696\ufe0f Advokat - Royxatdan otish")],
        ],
        resize_keyboard=True,
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! Adolat Online botiga xush kelibsiz.\n\nQuyidagi bolimlardan birini tanlang:",
        reply_markup=main_menu(),
    )

async def loyiha(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(LOYIHA, reply_markup=main_menu())

# ── FUQARO ──────────────────────────────────────────
async def fuqaro_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "Fuqaro murojaati boshlandi.\nBekor qilish: /bekor\n\n" + LINE + "\n1. F.I.O kiriting:",
        reply_markup=ReplyKeyboardRemove(),
    )
    return F_FIO

async def f_fio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["fio"] = update.message.text
    await update.message.reply_text("2. Telefon raqamingizni kiriting (+998901234567):")
    return F_PHONE

async def f_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["phone"] = update.message.text
    await update.message.reply_text("3. Viloyat va shahringizni kiriting:")
    return F_REGION

async def f_region(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["region"] = update.message.text
    await update.message.reply_text(
        "4. Huquqiy yonalishni tanlang:",
        reply_markup=ReplyKeyboardMarkup([
            ["Jinoyat huquqi", "Fuqarolik huquqi"],
            ["Mehnat huquqi", "Oilaviy huquq"],
            ["Yer masalalari", "Meros masalalari"],
            ["Sud ishlari", "Boshqa"],
        ], resize_keyboard=True, one_time_keyboard=True),
    )
    return F_DIRECTION

async def f_direction(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["direction"] = update.message.text
    await update.message.reply_text(
        "5. Siz uchun qulay vaqtni tanlang:",
        reply_markup=ReplyKeyboardMarkup([
            ["Ertalab 9:00-12:00", "Kunduzi 12:00-17:00"],
            ["Kechqurun 17:00-20:00", "Istalgan vaqt"],
        ], resize_keyboard=True, one_time_keyboard=True),
    )
    return F_TIME

async def f_time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["vaqt"] = update.message.text
    await update.message.reply_text(
        "6. Muammongizni batafsil yozing:",
        reply_markup=ReplyKeyboardRemove(),
    )
    return F_PROBLEM

async def f_problem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["muammo"] = update.message.text
    d = context.user_data
    user = update.effective_user

    await update.message.reply_text(
        LINE + "\nMurojaatingiz qabul qilindi!\nTez orada mutaxassis boglanadi.\n" + LINE,
        reply_markup=main_menu(),
    )

    msg = (
        "\U0001f6a8 YANGI FUQARO MUROJAATI\n" + LINE + "\n"
        "\U0001f464 F.I.O: " + d.get("fio", "-") + "\n"
        "\U0001f4de Telefon: " + d.get("phone", "-") + "\n"
        "\U0001f4cd Viloyat/Shahar: " + d.get("region", "-") + "\n"
        "\u2696\ufe0f Yonalish: " + d.get("direction", "-") + "\n"
        "\U0001f551 Qulay vaqt: " + d.get("vaqt", "-") + "\n"
        "\U0001f4dd Muammo:\n" + d.get("muammo", "-") + "\n"
        + LINE + "\n"
        "ID: " + str(user.id) + " | @" + (user.username or "yoq")
    )

    try:
        await context.bot.send_message(chat_id=ADMIN_ID, text=msg)
    except Exception as e:
        logger.error(f"Xato: {e}")

    context.user_data.clear()
    return ConversationHandler.END

# ── ADVOKAT ──────────────────────────────────────────
async def advokat_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "Advokat anketa boshlandi.\nBekor qilish: /bekor\n\n" + LINE + "\n1. F.I.O kiriting:",
        reply_markup=ReplyKeyboardRemove(),
    )
    return A_FIO

async def a_fio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["fio"] = update.message.text
    await update.message.reply_text("2. Litsenziya raqamini kiriting:")
    return A_LIC

async def a_lic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["license"] = update.message.text
    await update.message.reply_text("3. Ish tajribasi (necha yil):")
    return A_EXP

async def a_exp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["experience"] = update.message.text
    await update.message.reply_text(
        "4. Yonalishingizni tanlang:",
        reply_markup=YONALISHLAR,
    )
    return A_DIR

async def a_dir(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["direction"] = update.message.text
    await update.message.reply_text("5. Viloyatni kiriting:")
    return A_REG

async def a_reg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["region"] = update.message.text
    await update.message.reply_text("6. Tuman yoki Shaharni kiriting:")
    return A_DIST

async def a_dist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["district"] = update.message.text
    await update.message.reply_text("7. Telefon raqamingizni kiriting (+998901234567):")
    return A_PHONE

async def a_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["phone"] = update.message.text
    await update.message.reply_text("8. Telegram usernamingizni kiriting (@username):")
    return A_USER

async def a_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["tg_username"] = update.message.text
    await update.message.reply_text(
        "9. Onlayn ishlay olasizmi?",
        reply_markup=ReplyKeyboardMarkup([
            ["Online", "Offline"],
            ["Online va Offline"],
        ], resize_keyboard=True, one_time_keyboard=True),
    )
    return A_ONLINE

async def a_online(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["online"] = update.message.text
    await update.message.reply_text(
        "10. Ish vaqtini kiriting (masalan: Du-Ju 09:00-18:00):",
        reply_markup=ReplyKeyboardRemove(),
    )
    return A_WORK

async def a_work(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["worktime"] = update.message.text
    await update.message.reply_text("11. Ozingiz haqingizda qisqacha malumot yozing:")
    return A_BIO

async def a_bio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["bio"] = update.message.text
    d = context.user_data
    user = update.effective_user

    await update.message.reply_text(
        LINE + "\nAnketangiz qabul qilindi!\nTez orada moderator boglanadi.\n" + LINE,
        reply_markup=main_menu(),
    )

    msg = (
        "\U0001f4cb YANGI ADVOKAT ANKETA\n" + LINE + "\n"
        "\U0001f464 F.I.O: " + d.get("fio", "-") + "\n"
        "\U0001f4c4 Litsenziya: " + d.get("license", "-") + "\n"
        "\U0001f4c5 Tajriba: " + d.get("experience", "-") + " yil\n"
        "\u2696\ufe0f Yonalish: " + d.get("direction", "-") + "\n"
        "\U0001f5fa Viloyat: " + d.get("region", "-") + "\n"
        "\U0001f3d9 Tuman/Shahar: " + d.get("district", "-") + "\n"
        "\U0001f4de Telefon: " + d.get("phone", "-") + "\n"
        "\u2708\ufe0f Telegram: " + d.get("tg_username", "-") + "\n"
        "\U0001f4bb Xizmat turi: " + d.get("online", "-") + "\n"
        "\U0001f550 Ish vaqti: " + d.get("worktime", "-") + "\n"
        "\U0001f4dd Qisqacha: " + d.get("bio", "-") + "\n"
        + LINE + "\n"
        "ID: " + str(user.id)
    )

    try:
        await context.bot.send_message(chat_id=ADMIN_ID, text=msg)
    except Exception as e:
        logger.error(f"Xato: {e}")

    context.user_data.clear()
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("Bekor qilindi.", reply_markup=main_menu())
    return ConversationHandler.END

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Quyidagi tugmalardan foydalaning:", reply_markup=main_menu())

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    fuqaro_conv = ConversationHandler(
        entry_points=[MessageHandler(filters.Regex("^.*Fuqaro.*$"), fuqaro_start)],
        states={
            F_FIO:       [MessageHandler(filters.TEXT & ~filters.COMMAND, f_fio)],
            F_PHONE:     [MessageHandler(filters.TEXT & ~filters.COMMAND, f_phone)],
            F_REGION:    [MessageHandler(filters.TEXT & ~filters.COMMAND, f_region)],
            F_DIRECTION: [MessageHandler(filters.TEXT & ~filters.COMMAND, f_direction)],
            F_TIME:      [MessageHandler(filters.TEXT & ~filters.COMMAND, f_time)],
            F_PROBLEM:   [MessageHandler(filters.TEXT & ~filters.COMMAND, f_problem)],
        },
        fallbacks=[CommandHandler("bekor", cancel)],
    )

    advokat_conv = ConversationHandler(
        entry_points=[MessageHandler(filters.Regex("^.*Advokat.*$"), advokat_start)],
        states={
            A_FIO:    [MessageHandler(filters.TEXT & ~filters.COMMAND, a_fio)],
            A_LIC:    [MessageHandler(filters.TEXT & ~filters.COMMAND, a_lic)],
            A_EXP:    [MessageHandler(filters.TEXT & ~filters.COMMAND, a_exp)],
            A_DIR:    [MessageHandler(filters.TEXT & ~filters.COMMAND, a_dir)],
            A_REG:    [MessageHandler(filters.TEXT & ~filters.COMMAND, a_reg)],
            A_DIST:   [MessageHandler(filters.TEXT & ~filters.COMMAND, a_dist)],
            A_PHONE:  [MessageHandler(filters.TEXT & ~filters.COMMAND, a_phone)],
            A_USER:   [MessageHandler(filters.TEXT & ~filters.COMMAND, a_user)],
            A_ONLINE: [MessageHandler(filters.TEXT & ~filters.COMMAND, a_online)],
            A_WORK:   [MessageHandler(filters.TEXT & ~filters.COMMAND, a_work)],
            A_BIO:    [MessageHandler(filters.TEXT & ~filters.COMMAND, a_bio)],
        },
        fallbacks=[CommandHandler("bekor", cancel)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("^.*Loyiha haqida$"), loyiha))
    app.add_handler(fuqaro_conv)
    app.add_handler(advokat_conv)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown))

    logger.info("Bot ishga tushdi!")
    app.run_polling()

if __name__ == "__main__":
    main()
