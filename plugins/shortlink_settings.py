"""Bot administrator controls for URL shortening."""

from pyrogram import Client, filters
from info import ADMINS
from database.users_chats_db import db


@Client.on_message(
    filters.command(["setshortlinkon", "setshortlinkoff"])
    & filters.user(ADMINS)
    & filters.incoming
)
async def set_shortlink_mode(client, message):
    enabled = message.command[0].lower() == "setshortlinkon"
    try:
        await db.set_setting("URL_SHORTENER_ENABLED", enabled)
    except Exception:
        await message.reply_text("Unable to save the shortener setting. Please try again.")
        return
    state = "ON" if enabled else "OFF"
    await message.reply_text(
        f"URL shortener: {state}\n"
        "This setting applies to newly generated links. Other access rules are unchanged."
    )
