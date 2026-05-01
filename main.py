import os
from dotenv import load_dotenv
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery, User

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


def build_main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📘 Bantuan", callback_data="menu_help")],
            [InlineKeyboardButton("🏓 Ping", callback_data="menu_ping")],
            [InlineKeyboardButton("ℹ️ Info Akun Saya", callback_data="menu_me")],
            [InlineKeyboardButton("📋 Salin ID Telegram", callback_data="menu_copy_id")],
        ]
    )


def format_user_info(user: User | None) -> str:
    if not user:
        return "Informasi user tidak ditemukan."

    username = f"@{user.username}" if user.username else "(tidak ada username)"
    return (
        "👋 Selamat datang! Bot Pyrogram aktif.\n\n"
        "📌 Informasi akun Telegram kamu:\n"
        f"- ID: `{user.id}`\n"
        f"- Nama depan: {user.first_name or '-'}\n"
        f"- Nama belakang: {user.last_name or '-'}\n"
        f"- Username: {username}\n"
        f"- Bahasa: {user.language_code or '-'}\n\n"
        "Gunakan tombol di bawah untuk akses otomatis."
    )


@app.on_message(filters.command("start"))
async def start_handler(client: Client, message: Message):
    await message.reply_text(
        format_user_info(message.from_user),
        reply_markup=build_main_menu()
    )


@app.on_message(filters.command("help"))
async def help_handler(client: Client, message: Message):
    await message.reply_text(
        "Daftar perintah:\n"
        "/start - Memulai bot + informasi akun\n"
        "/help - Bantuan\n"
        "/ping - Cek bot aktif\n"
        "/echo teks - Mengulang teks",
        reply_markup=build_main_menu()
    )


@app.on_message(filters.command("ping"))
async def ping_handler(client: Client, message: Message):
    await message.reply_text("Pong! ✅", reply_markup=build_main_menu())


@app.on_message(filters.command("echo"))
async def echo_handler(client: Client, message: Message):
    text = message.text.split(maxsplit=1)

    if len(text) < 2:
        await message.reply_text("Gunakan format: /echo halo", reply_markup=build_main_menu())
        return

    await message.reply_text(text[1], reply_markup=build_main_menu())


@app.on_callback_query(filters.regex(r"^menu_"))
async def menu_callback_handler(client: Client, callback_query: CallbackQuery):
    data = callback_query.data

    if data == "menu_help":
        text = (
            "Daftar perintah:\n"
            "/start - Memulai bot + informasi akun\n"
            "/help - Bantuan\n"
            "/ping - Cek bot aktif\n"
            "/echo teks - Mengulang teks"
        )
    elif data == "menu_ping":
        text = "Pong! ✅"
    elif data == "menu_me":
        text = format_user_info(callback_query.from_user)
    elif data == "menu_copy_id":
        user_id = callback_query.from_user.id if callback_query.from_user else "-"
        text = (
            "📋 ID Telegram kamu ditampilkan di bawah.\n"
            "Tap/tekan lama pada angka untuk menyalin:\n"
            f"`{user_id}`"
        )
    else:
        text = "Menu tidak dikenali."

    if callback_query.message:
        await callback_query.message.edit_text(text, reply_markup=build_main_menu())

    if data == "menu_copy_id" and callback_query.from_user:
        await callback_query.answer(f"ID kamu: {callback_query.from_user.id}", show_alert=True)
    else:
        await callback_query.answer()


@app.on_message(filters.text & filters.private)
async def private_text_handler(client: Client, message: Message):
    await message.reply_text(
        f"Kamu mengirim: {message.text}",
        reply_markup=build_main_menu()
    )


if __name__ == "__main__":
    print("Bot sedang berjalan...")
    app.run()
