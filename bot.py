import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# --- تنظیمات اولیه ---
TOKEN = os.environ.get("TOKEN")

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- تابع کمکی برای ارسال فایل ---
async def send_pdf(query, file_name, display_name):
    try:
        with open(file_name, 'rb') as f:
            await query.message.reply_document(document=f, filename=display_name)
    except FileNotFoundError:
        await query.message.reply_text(f"⚠️ شرمنده، فایل {display_name} فعلاً موجود نیست!")

# --- شروع ربات ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📝 امتحان بعدی چیه؟", callback_data='next_exam')],
        [InlineKeyboardButton("📚 دنبال جزوه میگردم", callback_data='find_notes')],
        [InlineKeyboardButton("🍿 خستم، فیلمی سریالی چیزی معرفی کن", callback_data='fun_stuff')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("بفرما داخل دکتر، دم در بده! 😎\nچه کمکی از دستم برمیاد؟", reply_markup=reply_markup)

# --- مدیریت دکمه‌ها ---
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    # --- بخش امتحان بعدی ---
    if data == 'next_exam':
        text = ("🔴 <b>میان ترم فیزیولوژی</b>\n\n"
                "📆 <b>تاریخ برگزاری:</b> سه شنبه ۲۴ آذر ماه ۱۴۰۵\n"
                "⏰ <b>ساعت برگزاری:</b> ۹:۰۰\n\n"
                "📊 <b>بارم کل:</b> ۱۰.۵ نمره!\n"
                "👨‍🏫 استاد سلطانی: ۵.۵ نمره\n"
                "👩‍🏫 استاد نوذری: ۵ نمره")
        keyboard = [
            [InlineKeyboardButton("📖 چی بخونم؟", callback_data='what_to_study')],
            [InlineKeyboardButton("🆘 هیچی نخوندم، خلاصه داری؟", callback_data='no_summary')],
            [InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='main_menu')]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='HTML')

    elif data == 'no_summary':
        keyboard = [[InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='next_exam')]]
        await query.edit_message_text("😅 شرمنده هنوز چیزی نداریم!", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data == 'what_to_study':
        keyboard = [
            [InlineKeyboardButton("👨‍🏫 استاد زهرا سلطانی", callback_data='prof_soltani')],
            [InlineKeyboardButton("👩‍🏫 استاد معصومه نوذری", callback_data='prof_nozari')],
            [InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='next_exam')]
        ]
        await query.edit_message_text("کدوم استاد؟ 🤔", reply_markup=InlineKeyboardMarkup(keyboard))

    # --- بخش استاد سلطانی ---
    elif data == 'prof_soltani':
        keyboard = [
            [InlineKeyboardButton("📑 تک تک بده", callback_data='soltani_parts')],
            [InlineKeyboardButton("📦 کلش رو بده", callback_data='soltani_full')],
            [InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='what_to_study')]
        ]
        await query.edit_message_text("جزوه استاد سلطانی رو چطور می‌خوای؟", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data == 'soltani_parts':
        await query.edit_message_text("در حال ارسال فایل‌های تک‌تک استاد سلطانی... (۱ از ۷)")
        await send_pdf(query, 'soltani_part1.pdf', 'جزوه سلطانی - بخش ۱')
        await send_pdf(query, 'soltani_part2.pdf', 'جزوه سلطانی - بخش ۲')
        await send_pdf(query, 'soltani_part3.pdf', 'جزوه سلطانی - بخش ۳')
        await send_pdf(query, 'soltani_part4.pdf', 'جزوه سلطانی - بخش ۴')
        await send_pdf(query, 'soltani_part5.pdf', 'جزوه سلطانی - بخش ۵')
        await send_pdf(query, 'soltani_part6.pdf', 'جزوه سلطانی - بخش ۶')
        await send_pdf(query, 'soltani_part7.pdf', 'جزوه سلطانی - بخش ۷')
        keyboard = [[InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='prof_soltani')]]
        await query.message.reply_text("تموم شد! چیز دیگه‌ای لازم داری؟", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data == 'soltani_full':
        await query.edit_message_text("در حال ارسال فایل کامل استاد سلطانی...")
        await send_pdf(query, 'soltani_full.pdf', 'جزوه کامل سلطانی')
        keyboard = [[InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='prof_soltani')]]
        await query.message.reply_text("بفرما! چیز دیگه‌ای لازم داری؟", reply_markup=InlineKeyboardMarkup(keyboard))

    # --- بخش استاد نوذری ---
    elif data == 'prof_nozari':
        keyboard = [
            [InlineKeyboardButton("📑 تک تک بده", callback_data='nozari_parts')],
            [InlineKeyboardButton("📦 کلش رو بده", callback_data='nozari_full')],
            [InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='what_to_study')]
        ]
        await query.edit_message_text("جزوه استاد نوذری رو چطور می‌خوای؟", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data == 'nozari_parts':
        await query.edit_message_text("در حال ارسال فایل‌های تک‌تک استاد نوذری... (۱ از ۵)")
        await send_pdf(query, 'nozari_part1.pdf', 'جزوه نوذری - بخش ۱')
        await send_pdf(query, 'nozari_part2.pdf', 'جزوه نوذری - بخش ۲')
        await send_pdf(query, 'nozari_part3.pdf', 'جزوه نوذری - بخش ۳')
        await send_pdf(query, 'nozari_part4.pdf', 'جزوه نوذری - بخش ۴')
        await send_pdf(query, 'nozari_part5.pdf', 'جزوه نوذری - بخش ۵')
        keyboard = [[InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='prof_nozari')]]
        await query.message.reply_text("تموم شد! چیز دیگه‌ای لازم داری؟", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data == 'nozari_full':
        await query.edit_message_text("در حال ارسال فایل کامل استاد نوذری...")
        await send_pdf(query, 'nozari_full.pdf', 'جزوه کامل نوذری')
        keyboard = [[InlineKeyboardButton("⬅️ بازگشت به قبل", callback_data='prof_nozari')]]
        await query.message.reply_text("بفرما! چیز دیگه‌ای لازم داری؟", reply_markup=InlineKeyboardMarkup(keyboard))

    # --- بخش‌های دیگر (فعلاً خالی) ---
    elif data in ['find_notes', 'fun_stuff']:
        keyboard = [[InlineKeyboardButton("⬅️ بازگشت به منوی اصلی", callback_data='main_menu')]]
        await query.edit_message_text("🚧 این بخش به زودی تکمیل می‌شود...", reply_markup=InlineKeyboardMarkup(keyboard))

    # --- بازگشت به منوی اصلی ---
    elif data == 'main_menu':
        keyboard = [
            [InlineKeyboardButton("📝 امتحان بعدی چیه؟", callback_data='next_exam')],
            [InlineKeyboardButton("📚 دنبال جزوه میگردم", callback_data='find_notes')],
            [InlineKeyboardButton("🍿 خستم، فیلمی سریالی چیزی معرفی کن", callback_data='fun_stuff')]
        ]
        await query.edit_message_text("منوی اصلی. یک گزینه انتخاب کن:", reply_markup=InlineKeyboardMarkup(keyboard))

def main():
    if not TOKEN:
        print("خطا: توکن تنظیم نشده است.")
        return

    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))

    print("ربات روشن شد...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
