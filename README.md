# Telegram Referral Bot

This copy uses a flat layout: every Python module is in the repository root, and imports match those filenames. It does not contain package `__init__.py` files.

## Run

BotHost starts the bot with `python -m main`. Dependencies are listed in `requirements.txt`.

Set `BOT_TOKEN` and `MASTER_ADMIN_ID` in the BotHost environment. Keep real tokens out of GitHub. Crypto Pay settings can be set there when withdrawals are enabled.

## Referral checks

In `/adminka`, use **Антифрод** to review suspicious referrals, or **Рефералы** to inspect an inviter and their referrals by username or Telegram ID. The bot checks usernames and profile photos. A referral without a username or profile photo is held for an administrator and receives no automatic reward until approved.

The Telegram Bot API does not provide a user's account creation date. The date shown by the bot is when that person first started this bot, not when their Telegram account was created.
