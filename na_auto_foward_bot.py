from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv
import os

# .env 파일 불러오기
load_dotenv()

BOT_TOKEN = os.environ['BOT_TOKEN']
CHANNEL_ID = int(os.environ['CHANNEL_ID'])
#TARGET_GROUP_IDS = int(os.environ['TARGET_GROUP_IDS'])
raw = os.environ["TARGET_GROUP_IDS"]
TARGET_GROUP_IDS = [int(x.strip()) for x in raw.split(",") if x.strip()]

async def forward_channel_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not (update.channel_post and update.channel_post.chat.id == CHANNEL_ID):
        return
    for target in TARGET_GROUP_IDS:
        # 한 곳이 실패해도(봇이 방에 없음 등) 나머지 대상에는 계속 전달
        try:
            await context.bot.forward_message(
                chat_id=target,
                from_chat_id=CHANNEL_ID,
                message_id=update.channel_post.message_id
            )
        except Exception as e:
            print(f"전달 실패 (대상 {target}, 메시지 {update.channel_post.message_id}): {e}")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, forward_channel_post))

app.run_polling()
