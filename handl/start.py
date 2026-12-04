
import os
from dotenv import load_dotenv

from aiogram import Router
from aiogram.filters import CommandStart, CommandObject
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyb import main_keyboard, admin_main_keyboard, cancel_keyboard
from tz import TZ

load_dotenv()

start_router = Router()

admin_id_env = os.getenv("ADMIN_ID")
ADMIN_ID = int(admin_id_env) if admin_id_env else 0


@start_router.message(CommandStart())
async def start(
    message: Message,
    state: FSMContext,
    command: CommandObject
):
    # Меню адміністратора
    if message.from_user.id == ADMIN_ID:
        await message.answer(
            "Вітаю, адміне!",
            parse_mode="HTML",
            reply_markup=admin_main_keyboard()
        )
        return

    # Тарифи Beauty Bot
    tariffs = {
        "beauty_start": {
            "name": "START",
            "features": (
                "Онлайн-запис клієнтів, Google Calendar, "
                "перегляд і скасування записів, нагадування, "
                "інформація про салон, базова адмінпанель."
            )
        },
        "beauty_pro": {
            "name": "PRO",
            "features": (
                "Усі можливості START, розширений розклад, CRM, "
                "історія відвідувань, програма лояльності, "
                "автоматизовані повідомлення та статистика."
            )
        },
        "beauty_business": {
            "name": "BUSINESS",
            "features": (
                "Усі можливості PRO, кілька майстрів, "
                "окремі графіки, передоплата, вебпанель "
                "та розширена аналітика."
            )
        }
    }

    # TUTOR BOT
    tutor_bot = {
        "name": "TUTOR BOT",
        "features": (
            "Організація груп та учнів, розклад занять, "
            "домашні завдання, навчальні матеріали, "
            "нагадування та інформація про репетитора."
        )
    }

    args = command.args

    # Перевірка тарифів Beauty Bot
    tariff = tariffs.get(args)

    if tariff:
        await state.update_data(
            types=f"Beauty Bot — тариф {tariff['name']}",
            func=tariff["features"]
        )

        await state.set_state(TZ.waiting_for_money)

        await message.answer(
            f"👋 Чудово! Ви обрали тариф "
            f"<b>{tariff['name']}</b> для Beauty Bot.\n\n"
            f"🛠 <b>Функціонал тарифу:</b>\n"
            f"{tariff['features']}\n\n"
            f"<b>Крок 3/4:</b> Вкажіть бажаний бюджет "
            f"або додаткові побажання щодо замовлення:",
            parse_mode="HTML",
            reply_markup=cancel_keyboard()
        )
        return

    # Перевірка переходу з TUTOR BOT

# Тарифи TUTOR BOT
tutor_tariffs = {
    "tutor_basic": {
        "name": "BASIC",
        "price": "499 грн",
        "features": (
            "Групи та учні\n"
            "Розклад занять\n"
            "Домашні завдання\n"
            "Навчальні матеріали\n"
            "Нагадування\n"
            "Інформація про репетитора"
        )
    },
    "tutor_plus": {
        "name": "PLUS",
        "price": "999 грн",
        "features": (
            "Усе з BASIC\n"
            "Облік відвідуваності\n"
            "Облік оплачених занять\n"
            "Облік оплат і заборгованостей\n"
            "Статистика учнів"
        )
    },
    "tutor_pro": {
        "name": "PRO",
        "price": "1 499 грн",
        "features": (
            "Усе з PLUS\n"
            "Тести та контрольні\n"
            "Здача домашніх завдань\n"
            "Автоматичні звіти\n"
            "Повідомлення батькам\n"
            "Запис на заняття"
        )
    }
}

args = command.args

# Перевірка тарифів Beauty Bot
tariff = tariffs.get(args)

if tariff:
    await state.update_data(
        types=f"Beauty Bot — тариф {tariff['name']}",
        func=tariff["features"]
    )

    await state.set_state(TZ.waiting_for_money)

    await message.answer(
        f"👋 Чудово! Ви обрали тариф "
        f"<b>{tariff['name']}</b> для Beauty Bot.\n\n"
        f"🛠 <b>Функціонал тарифу:</b>\n"
        f"{tariff['features']}\n\n"
        f"<b>Крок 3/4:</b> Вкажіть бажаний бюджет "
        f"або додаткові побажання щодо замовлення:",
        parse_mode="HTML",
        reply_markup=cancel_keyboard()
    )
    return

    # Перевірка тарифів TUTOR BOT
    tutor_tariff = tutor_tariffs.get(args)

    if tutor_tariff:
        await state.clear()

        await state.update_data(
            types=(
                f"TUTOR BOT — тариф {tutor_tariff['name']} "
                f"({tutor_tariff['price']})"
            ),
            func=tutor_tariff["features"]
        )

        await state.set_state(TZ.waiting_for_money)

        await message.answer(
            f"👋 Ви обрали тариф <b>{tutor_tariff['name']}</b> "
            f"для TUTOR BOT.\n\n"
            f"💰 <b>Вартість:</b> {tutor_tariff['price']}\n\n"
            f"📚 <b>Функціонал:</b>\n"
            f"{tutor_tariff['features']}\n\n"
            f"<b>Крок 3/4:</b> Вкажіть бажаний бюджет "
            f"або додаткові побажання щодо замовлення:",
            parse_mode="HTML",
            reply_markup=cancel_keyboard()
        )
        return


        await state.set_state(TZ.waiting_for_money)

        await message.answer(
            "👋 Чудово! Ви зацікавилися <b>TUTOR BOT</b>!\n\n"
            "📚 <b>Основний функціонал:</b>\n"
            f"{tutor_bot['features']}\n\n"
            "<b>Крок 3/4:</b> Вкажіть бажаний бюджет "
            "або додаткові побажання щодо замовлення:",
            parse_mode="HTML",
            reply_markup=cancel_keyboard()
        )
        return

    # Звичайне привітання
    text = (
        "👋 <b>Вітаю у BotStudio!</b>\n\n"
        "Ми створюємо <i>сучасних Telegram-ботів</i>, "
        "які працюють на твій бізнес 24/7: "
        "залучають клієнтів, приймають замовлення "
        "та автоматизують рутину.\n\n"
        "⚡ <b>Що ми пропонуємо:</b>\n\n"
        "🛍 <b>Боти-каталоги та Магазини</b> — "
        "прийом замовлень, оплат та онлайн-вітрина прямо в Telegram.\n"
        "📅 <b>Запис на послуги</b> — автоматичне бронювання часу.\n"
        "📥 <b>Лідогенерація та видача контенту</b> — "
        "автоматична видача файлів, гайдів, курсів.\n"
        "⚙️ <b>Кастомні рішення</b> — унікальна логіка "
        "під задачі вашого бізнесу.\n\n"
        "🎯 <b>Чому обирають нас:</b>\n"
        "• Сучасний та інтуїтивний дизайн\n"
        "• Швидкі сповіщення про нові заявки\n"
        "• Підтримка та допомога з запуском\n\n"
        "🔽 <b>Обери потрібну опцію нижче:</b>"
    )

    await message.answer(
        text,
        parse_mode="HTML",
        reply_markup=main_keyboard()
    )
