from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup

from emoji import icon

MENU_PROFILE = "Профиль"
INVITE = "Пригласить друга"

MAIN_MENU_ACTIONS = {
    MENU_PROFILE: "profile",
    INVITE: "invite",
    # Text fallbacks shown when Telegram rejects custom emoji keyboard icons.
    "👤 Профиль": "profile",
    f"🎁 {INVITE}": "invite",
    # Redirect buttons from older persistent keyboards to the new invite screen.
    "Меню": "invite",
    "⚙️ Меню": "invite",
    "🎁 Заработать": "invite",
}


def button(text: str, data: str, emoji: str, style: str | None = None) -> InlineKeyboardButton:
    return InlineKeyboardButton(
        text=text,
        callback_data=data,
        icon_custom_emoji_id=icon(emoji),
        style=style,
    )


def main_menu(is_admin: bool = False, premium: bool = True) -> ReplyKeyboardMarkup:
    if not premium:
        buttons = [KeyboardButton(text="👤 Профиль"), KeyboardButton(text=f"🎁 {INVITE}")]
    else:
        buttons = [
            KeyboardButton(text=MENU_PROFILE, icon_custom_emoji_id=icon("profile_button")),
            KeyboardButton(text=INVITE, icon_custom_emoji_id=icon("gift")),
        ]
    return ReplyKeyboardMarkup(
        keyboard=[buttons],
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder="Выберите раздел",
    )


def profile_menu(premium: bool = True) -> InlineKeyboardMarkup:
    if not premium:
        return InlineKeyboardMarkup(inline_keyboard=[[
            InlineKeyboardButton(text="⬇️ Вывод", callback_data="user:withdraw"),
            InlineKeyboardButton(text="🕒 История", callback_data="user:history"),
        ]])
    return InlineKeyboardMarkup(inline_keyboard=[
        [button("Вывод", "user:withdraw", "withdraw"), button("История", "user:history", "history")],
    ])


def back_menu(is_admin: bool = False) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[button("Назад", "user:home", "back")]])


def sponsor_keyboard(sponsors: list[dict]) -> InlineKeyboardMarkup:
    rows = [[InlineKeyboardButton(text=s.get("title") or s["chat_id"], url=s["invite_url"], icon_custom_emoji_id=icon("link"))] for s in sponsors]
    rows.append([button("Проверить подписку", "user:check_sub", "check")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def admin_menu(is_master: bool = False) -> InlineKeyboardMarkup:
    specs = [
        ("Статистика", "admin:stats", "statistics"), ("Пользователи", "admin:users", "search"),
        ("Спонсоры", "admin:sponsors", "sponsors"), ("Рефералы", "admin:referrals", "referrals"),
        ("Балансы", "admin:balances", "wallet"), ("Выводы", "admin:withdrawals", "withdraw"),
        ("Настройки", "admin:settings", "settings"), ("Рассылка", "admin:broadcast", "broadcast"),
        ("Антифрод", "admin:fraud", "shield"),
    ]
    if is_master:
        specs.append(("Администраторы", "admin:admins", "users"))
    rows = [[button(text, data, emoji)] for text, data, emoji in specs]
    rows.append([button("Назад", "user:home", "back")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def admin_back() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[button("В админ-панель", "admin:home", "back")]])
