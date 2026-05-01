import os
from dotenv import load_dotenv
from pyrogram import Client, filters
from pyrogram.types import Message

load_dotenv()

API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
SESSION_NAME = os.getenv("SESSION_NAME", "my_bot")

if not API_ID or not API_HASH or not BOT_TOKEN:
    raise ValueError("API_ID, API_HASH, dan BOT_TOKEN wajib diisi di file .env")

app = Client(
    SESSION_NAME,
    api_id=int(API_ID),
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


@app.on_message(filters.command("start"))
async def start_handler(client: Client, message: Message):
    await message.reply_text(
        "Halo! Bot Pyrogram aktif.\n\n"
        "Kirim /help untuk melihat daftar perintah."
    )


@app.on_message(filters.command("help"))
async def help_handler(client: Client, message: Message):
    await message.reply_text(
        "Daftar perintah:\n"
        "/start - Memulai bot\n"
        "/help - Bantuan\n"
        "/ping - Cek bot aktif\n"
        "/echo teks - Mengulang teks"
    )


@app.on_message(filters.command("ping"))
async def ping_handler(client: Client, message: Message):
    await message.reply_text("Pong!")


@app.on_message(filters.command("echo"))
async def echo_handler(client: Client, message: Message):
    text = message.text.split(maxsplit=1)

    if len(text) < 2:
        await message.reply_text("Gunakan format: /echo halo")
        return

    await message.reply_text(text[1])


@app.on_message(filters.text & filters.private)
async def private_text_handler(client: Client, message: Message):
    await message.reply_text(
        f"Kamu mengirim: {message.text}"
    )


if __name__ == "__main__":
    print("Bot sedang berjalan...")
    app.run()
