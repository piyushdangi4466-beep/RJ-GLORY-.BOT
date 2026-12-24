# RJ GLORY Bot

## Deploy
Set these environment variables on your Python host:
- `BOT_TOKEN`: token from @BotFather (keep it secret)
- `ADMIN_ID`: your numeric Telegram user ID

Install dependencies with `pip install -r requirements.txt`.
Start command: `python bot.py`.

Admin: send `/myid` to the bot to find your numeric ID, configure it as `ADMIN_ID`, restart the bot, then send documents/videos/photos to the bot in private chat. It replies with a shareable deep link.

Users: `/start` and `/files`.

Note: use persistent disk/storage for `files.db`, otherwise the saved file catalogue can be lost when the host restarts or redeploys.
