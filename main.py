import logging
import os
from typing import Final

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# Read configuration from environment for safer hosting on other servers
TOKEN: Final = os.getenv('TELEGRAM_TOKEN', '8774973767:AAESEoYMQquR77_wk2NLTPjf0K0f73hDbeo')
BOT_USERNAME: Final = '@bunmenghengbot'
# គីមីថ្នាក់ទី10 ជំពូកទី1-មេរៀនទី1-ទ្រឹស្តីអាតូម
VIDEO_LINK1: Final = 'https://youtu.be/sdzx7MwsvUQ?si=tp54w-h8RssyUWcZ'
VIDEO_LINK2: Final = 'https://youtu.be/7cLZW555dEs?si=BwELfYoRFPfO2PeM'
VIDEO_LINK3: Final = 'https://youtu.be/Grg2bO8U9XY?si=p2wcOiYxziBYEALZ'
VIDEO_LINK4: Final = 'https://youtu.be/Vck5qRD3vsQ?si=fnKgoa4UA4q6TKdq'
VIDEO_LINK5: Final = 'https://youtu.be/ejm9LiVBZpc?si=KUBVZ8UQoVar-DPl'
VIDEO_LINK6: Final = 'https://youtu.be/8f9z27HyJD0?si=97DOFWlrOBtDirAQ'
VIDEO_LINK7: Final = 'https://youtu.be/X3-MtQz_Pms?si=XWBx2RvvihqaX4tE'
VIDEO_LINK8: Final = 'https://youtu.be/_kKa-xnmWx8?si=UjWaWOX3HSqqe91y'
VIDEO_LINK9: Final = 'https://youtu.be/hEMaeSs4D08?si=OWc9iHsjOEllh0mY'
#គីមីវិទ្យាថ្នាក់ទី10​ | ជំពូកទី1-មេរៀនទី2 ទម្រង់អាតូម
VIDEO_LINK10: Final = 'https://youtu.be/EnWok4KNBso?si=Efw6lysAinVAh6pV'
VIDEO_LINK11: Final = ''
VIDEO_LINK12: Final = ''
VIDEO_LINK13: Final = ''
VIDEO_LINK14: Final = ''
VIDEO_LINK15: Final = ''
WEBHOOK_URL: Final = os.getenv('WEBHOOK_URL')
WEBHOOK_PATH: Final = os.getenv('WEBHOOK_PATH', 'telegram')
PORT: Final = int(os.getenv('PORT', '5000'))

# Basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Hello! Thank you for chatting with me.')


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Please contact me if you have any questions or need assistance. I am here to help you!')


async def custom_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('This is a custom command response. You can customize this message as per your requirements.')


async def owner_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message is None:
        return

    await update.message.reply_text('this is chat for admin @MengHeng_KH.')


def handle_response(text: str) -> str:
    processed: str = text.lower().strip()
    processed = processed.replace('\u200b', '').replace('\ufeff', '')

    if 'hello' in processed:
        return 'I am good!'

    if 'how are you' in processed:
        return 'I am doing well, thank you for asking!'

    if 'what is your name' in processed:
        return "My name is Bun Meng Heng, and I am a chatbot created to assist you.and you can chat to owner @MengHeng_KH"

    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម' in processed and '(ត)' not in processed and '(ត1)' not in processed and '(ត2)' not in processed and '(ត3)' not in processed and '(ត4)' not in processed and '(ត5)' not in processed and '(ត6)' not in processed and '(តចប់)' not in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម: {VIDEO_LINK1}'

    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(ត)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម:(ត) {VIDEO_LINK2}'
    
    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(ត1)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម: {VIDEO_LINK3}'

    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(ត2)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពួកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម: {VIDEO_LINK4}'
    
    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(ត3)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម: {VIDEO_LINK5}'

    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(ត4)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម: {VIDEO_LINK6}'

    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(ត5)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម: {VIDEO_LINK7}'

    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(ត6)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម: {VIDEO_LINK8}'

    if 'ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម(តចប់)' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី១ ទ្រឹស្ដីអាតូម:(ត-ចប់) {VIDEO_LINK9}'

    if 'ជំពូកទី១-មេរៀនទី២ ទម្រងអាតូម' in processed:
        return f'គីមីវិទ្យា​ ថ្នាក់ទី១០​ | ជំពូកទី១-មេរៀនទី២ ទម្រងអាតូម: {VIDEO_LINK10}'
    
    if 'youtube' in processed:
        # default to first video when user mentions youtube without specifying
        return f'YouTube links: {VIDEO_LINK1} | {VIDEO_LINK2} | {VIDEO_LINK3} | {VIDEO_LINK4} | {VIDEO_LINK5} | {VIDEO_LINK6} | {VIDEO_LINK7} | {VIDEO_LINK8} | {VIDEO_LINK9} | {VIDEO_LINK10} | {VIDEO_LINK11} | {VIDEO_LINK12} | {VIDEO_LINK13} | {VIDEO_LINK14} | {VIDEO_LINK15}'

    return 'I do not understand what you wrote...'



async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message is None or update.message.text is None:
        return

    text: str = update.message.text
    chat_type: str = update.message.chat.type

    logger.info('User (%s) says: %s', update.message.chat.id, text)

    if chat_type in {'group', 'supergroup'}:
        if BOT_USERNAME in text:
            new_text: str = text.replace(BOT_USERNAME, '').strip()
            response: str = handle_response(new_text)
        else:
            return
    else:
        response: str = handle_response(text)

    await update.message.reply_text(response)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error('Update %s caused error %s', update, context.error)


def main() -> None:
    if not TOKEN:
        raise RuntimeError('Please set the TELEGRAM_TOKEN environment variable before starting the bot.')

    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start_command))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CommandHandler('custom', custom_command))
    application.add_handler(CommandHandler('owner', owner_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    application.add_error_handler(error_handler)

    if WEBHOOK_URL:
        application.run_webhook(
            listen='0.0.0.0',
            port=PORT,
            url_path=WEBHOOK_PATH,
            webhook_url=f'{WEBHOOK_URL.rstrip("/")}/{WEBHOOK_PATH}'
        )
    else:
        application.run_polling()


if __name__ == '__main__':
    main()
