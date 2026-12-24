import asyncio
import json
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
    WebAppInfo
)

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = "https://robertinio-dot.github.io/SnowyDreamBot/"

if not TOKEN:
    raise SystemExit("Не задан BOT_TOKEN. Добавь секрет BOT_TOKEN в Codespaces или переменную окружения.")

bot = Bot(token=TOKEN)
dp = Dispatcher()

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💌 Письмо")],
        [KeyboardButton(text="🎁 Сюрприз")],
        [KeyboardButton(text="🎮 Моё приключение")]
    ],
    resize_keyboard=True
)

games = {}


@dp.message(F.web_app_data)
async def web_app_data_handler(message: Message):
    print("WEB_APP_DATA:", message.web_app_data.data, flush=True)
    try:
        data = json.loads(message.web_app_data.data)
        if data.get("type") == "personal_answer":
            text = f"Ответ от любимой: {data.get('answer')} ❤️"
        else:
            text = f"Данные из мини-приложения: {data}"
        await bot.send_message(chat_id=ADMIN_ID, text=text)
    except Exception as e:
        await bot.send_message(chat_id=ADMIN_ID, text=f"Ошибка: {e}")


@dp.message(CommandStart())
async def start(message: Message):
    webapp_kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🎁 Открыть мини-приложение",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ])

    await message.answer(
        "Привет, моя хорошая! ❤️\n\n"
        "Добро пожаловать в маленькое "
        "новогоднее чудо! 🎄✨\n\n"
        "Здесь тебя ждёт кое-что особенное...\n\n"
        "Нажми на кнопку ниже, чтобы открыть мини-приложение 👇",
        reply_markup=webapp_kb
    )


@dp.message(lambda message: message.text == "💌 Письмо")
async def letter(message: Message):
    await message.answer(
        "🎄✨ Моё маленькое новогоднее чудо ✨🎄\n\n"
        "Любимая моя, это письмо для тебя! ❤️\n\n"
        "Знаешь, в Новый год принято загадывать желания, "
        "верить в чудеса и ждать чего-то волшебного. "
        "Но мне кажется, что своё самое прекрасное чудо "
        "я уже встретил — это ты, котёнок мой 😽.\n\n"
        "Я хочу сказать тебе огромное спасибо за то, "
        "что ты появилась в моей жизни. За каждую твою улыбку, "
        "за наши разговоры, прогулки, смешные моменты и даже "
        "за самые обычные дни, которые становятся особенными "
        "просто потому, что в них есть ты, любовь моя ❤️.\n\n"
        "Мне хочется, чтобы ты всегда улыбалась, "
        "чтобы твои глаза светились счастьем, "
        "чтобы у тебя всё получалось, а рядом всегда "
        "были любовь, тепло и забота 😊.\n\n"
        "Я хочу создавать с тобой ещё тысячи маленьких "
        "воспоминаний, гулять даже в самые холодные дни, "
        "смеяться над глупостями и просто наслаждаться "
        "тем, что мы есть друг у друга 💋.\n\n"
        "И если бы мне предложили загадать только одно "
        "желание на этот Новый год, я бы попросил, "
        "чтобы впереди у нас было ещё очень-очень много "
        "счастливых моментов вместе 😍.\n\n"
        "Пусть этот маленький подарок напомнит тебе об одном:\n\n"
        "Ты невероятно дорога мне. Ты моё самое тёплое чувство "
        "и одно из самых прекрасных событий в моей жизни. "
        "Люблю тебя, любимая моя 🤍.\n\n"
        "С Новым годом, моя любимая! 🎁❤️\n\n"
        "Твой Сашулик. ❤️"
    )


@dp.message(lambda message: message.text == "🎁 Сюрприз")
async def surprise(message: Message):
    await message.answer(
        "🎁 А вот и маленький сюрприз!\n\n"
        "Знаешь, что самое прекрасное в этом подарке?\n\n"
        "Он создан специально для тебя, "
        "с любовью от твоего Сашулика! ❤️🐱\n\n"
        "С Новым годом, моя любимая! 🎄✨"
    )


@dp.message(lambda message: message.text == "🎮 Моё приключение")
async def game_start(message: Message):
    games[message.from_user.id] = 1

    buttons = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🌲 В зимний парк",
                callback_data="route_park"
            ),
            InlineKeyboardButton(
                text="🏙 На площадь",
                callback_data="route_square"
            )
        ]
    ])

    await message.answer(
        "🎮 ПУТЕШЕСТВИЕ К НАШЕМУ ЧУДУ\n\n"
        "Здравствуй, любимая! ❤️\n\n"
        "Сегодня тебя ждёт маленькое приключение. "
        "Говорят, где-то в зимнем городке спрятан "
        "особенный подарок...\n\n"
        "Но сначала нужно выбрать маршрут!\n\n"
        "Куда отправимся?",
        reply_markup=buttons
    )


@dp.callback_query(lambda c: c.data.startswith("route_"))
async def route_choice(callback: CallbackQuery):
    games[callback.from_user.id] = 2

    buttons = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="❄️ Снег",
                callback_data="riddle_snow"
            ),
            InlineKeyboardButton(
                text="🌧 Дождь",
                callback_data="riddle_rain"
            )
        ]
    ])

    await callback.message.answer(
        "❄️ Ты отправилась по выбранному маршруту!\n\n"
        "Вокруг красивые снежинки, горят фонари, "
        "а впереди виднеется загадочная тропинка.\n\n"
        "Но пройти дальше можно, только отгадав загадку:\n\n"
        "«С неба падает зимой,\n"
        "Белый, мягкий и пушистый. Что это?»",
        reply_markup=buttons
    )

    await callback.answer()


@dp.callback_query(lambda c: c.data.startswith("riddle_"))
async def riddle_answer(callback: CallbackQuery):
    games[callback.from_user.id] = 3

    if callback.data == "riddle_snow":
        result = "Правильно! ❄️ Ты умничка!"
    else:
        result = "Не совсем! Правильный ответ — снег ❄️"

    buttons = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="13 августа",
                callback_data="date_august"
            ),
            InlineKeyboardButton(
                text="30 мая",
                callback_data="date_may"
            ),
            InlineKeyboardButton(
                text="1 сентября",
                callback_data="date_september"
            )
        ]
    ])

    await callback.message.answer(
        result + "\n\n"
        "Ты проходишь дальше! ❤️\n\n"
        "А теперь проверим, помнишь ли ты "
        "одну очень важную дату.\n\n"
        "Какого числа мы начали встречаться?",
        reply_markup=buttons
    )

    await callback.answer()


@dp.callback_query(lambda c: c.data.startswith("date_"))
async def date_answer(callback: CallbackQuery):
    games[callback.from_user.id] = 4

    if callback.data == "date_august":
        result = "Верно! 13 августа — особенный день для нас ❤️"
    else:
        result = "Не угадала! Это было 13 августа ❤️"

    buttons = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🎁 Красная",
                callback_data="box_red"
            ),
            InlineKeyboardButton(
                text="🎁 Золотая",
                callback_data="box_gold"
            ),
            InlineKeyboardButton(
                text="🎁 Серебряная",
                callback_data="box_silver"
            )
        ]
    ])

    await callback.message.answer(
        result + "\n\n"
        "Ты почти у цели!\n\n"
        "Перед тобой появились три загадочные коробки.\n"
        "В одной из них спрятан твой подарок.\n\n"
        "Какую выберешь?",
        reply_markup=buttons
    )

    await callback.answer()


@dp.callback_query(lambda c: c.data.startswith("box_"))
async def final_gift(callback: CallbackQuery):
    games.pop(callback.from_user.id, None)

    await callback.message.answer(
        "🎉 ТЫ НАШЛА СВОЙ ПОДАРОК! 🎉\n\n"
        "Любимая, наше маленькое приключение подошло "
        "к концу. ❤️\n\n"
        "Но знаешь что?\n\n"
        "Это приключение закончилось, "
        "а наша история только продолжается.\n\n"
        "Я не знаю, каким будет наше будущее. "
        "Но я точно знаю, с кем хочу его встречать.\n\n"
        "С тобой, моя любимая. ❤️\n\n"
        "Пусть впереди нас ждёт ещё много прогулок, "
        "смешных моментов, объятий и счастливых дней.\n\n"
        "С Новым годом, моя любимая! 🎄🎁\n\n"
        "Твой Сашулик. ❤️",
        reply_markup=keyboard
    )

    await callback.answer("Подарок открыт! ❤️")


@dp.message()
async def fallback(message: Message):
    await message.answer(
        "Я тебя не совсем понял 😊\n"
        "Нажми /start или выбери кнопку в меню ниже."
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())