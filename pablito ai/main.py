import logging
import openai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# === CONFIGURA TUS CLAVES ===
TELEGRAM_TOKEN = '8189434936:AAF_ksKDGR_w_D8lvkyM5jrTrxW3yH7RweI'
OPENAI_API_KEY = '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'

openai.api_key = OPENAI_API_KEY

# === LOGGING ===
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# === COMANDOS ===

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("¡Hola! Soy Pablito AI tu asistente virtual. Escribe un mensaje o usa /imagen descripción.")

# === CHATGPT ===

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",  # Puedes usar "gpt-3.5-turbo" si no tienes acceso a GPT-4
            messages=[{"role": "user", "content": user_message}]
        )
        await update.message.reply_text(response.choices[0].message.content)
    except Exception as e:
        await update.message.reply_text(f"Error: {str(e)}")

# === DALL-E ===

async def generar_imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prompt = " ".join(context.args)
    if not prompt:
        await update.message.reply_text("Por favor, escribe una descripción después del comando. Ej: /imagen un castillo volador")
        return
    try:
        response = openai.Image.create(
            prompt=prompt,
            n=1,
            size="512x512"
        )
        image_url = response['data'][0]['url']
        await update.message.reply_photo(photo=image_url, caption=f"Imagen generada: {prompt}")
    except Exception as e:
        await update.message.reply_text(f"Error generando la imagen: {str(e)}")

# === MAIN ===

if _name_ == '_main_':
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("imagen", generar_imagen))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    print("Bot iniciado...")
    app.run_polling()