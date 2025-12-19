import json
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ReplyKeyboardMarkup,
    KeyboardButton
)


BOT_TOKEN = "8013729447:AAH2rw-9gq0-VvB3KJ-NjQRF-QNijknSPWU"

# Инициализация бота
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# База данных городов с подробными описаниями
CITIES = {
    "москва": {
        "name": "Москва",
        "description": """🏙️ <b>Москва - столица Российской Федерации</b>

📌 <i>Основная информация:</i>
• Крупнейший город России и Европы
• Политический, экономический и культурный центр страны
• Расположена на реке Москве в центральной части России

🏛️ <i>Достопримечательности:</i>
• Московский Кремль и Красная площадь
• Храм Василия Блаженного
• Большой театр
• Останкинская телебашня
• ВДНХ

📊 <i>Характеристики:</i>
• Население: 13,1 млн человек (с агломерацией - 20 млн)
• Площадь: 2561 км²
• Основана: 1147 год
• Климат: умеренно-континентальный
• Часовой пояс: MSK (UTC+3)

🎭 <i>Культура:</i>
В городе работает более 400 музеев, 1000 библиотек, 170 театров. Москва является важнейшим транспортным узлом страны.""",
        "population": "13.1 млн человек",
        "rating": "⭐ 9.0/10"
    },

    "санкт-петербург": {
        "name": "Санкт-Петербург",
        "description": """🏙️ <b>Санкт-Петербург - северная столица России</b>

📌 <i>Основная информация:</i>
• Второй по величине город России
• Крупнейший научный, культурный и туристический центр
• Исторический центр включен в список Всемирного наследия ЮНЕСКО

🏛️ <i>Достопримечательности:</i>
• Государственный Эрмитаж
• Исаакиевский собор
• Петергоф с фонтанами
• Дворцовая площадь
• Крейсер "Аврора"

📊 <i>Характеристики:</i>
• Население: 5,6 млн человек
• Площадь: 1439 км²
• Основан: 1703 год Петром I
• Климат: умеренный морской
• Феномен: белые ночи (май-июль)

🎭 <i>Культура:</i>
Город известен как "культурная столица России". Здесь проводятся фестивали "Алые паруса", "Звезды белых ночей". Работает Мариинский театр.""",
        "population": "5.6 млн человек",
        "rating": "⭐ 9.2/10"
    },

    "казань": {
        "name": "Казань",
        "description": """🏙️ <b>Казань - столица Республики Татарстан</b>

📌 <i>Основная информация:</i>
• Крупный порт на левом берегу реки Волги
• Важный экономический, научный и культурный центр
• Город с тысячелетней историей (отпраздновал 1000-летие в 2005 году)

🏛️ <i>Достопримечательности:</i>
• Казанский Кремль (ЮНЕСКО)
• Мечеть Кул-Шариф
• Башня Сююмбике
• Храм всех религий
• Дворец земледельцев

📊 <i>Характеристики:</i>
• Население: 1,3 млн человек
• Площадь: 614 км²
• Основана: 1005 год (по официальной версии)
• Климат: умеренно-континентальный
• Особенность: переплетение русской и татарской культур

🎭 <i>Культура:</i>
Казань - один из самых многонациональных городов России. Здесь гармонично соседствуют мечети и православные храмы. Город известен Универсиадой 2013 года.""",
        "population": "1.3 млн человек",
        "rating": "⭐ 8.5/10"
    },

    "курск": {
        "name": "Курск",
        "description": """🏙️ <b>Курск - город в Центральной России</b>

📌 <i>Основная информация:</i>
• Административный центр Курской области
• Важный промышленный и культурный центр
• Город воинской славы (с 2007 года)
• Известен Курской битвой (1943 год) - одним из ключевых сражений Великой Отечественной войны

🏛️ <i>Достопримечательности:</i>
• Мемориальный комплекс "Курская дуга"
• Знаменский собор
• Красная площадь Курска
• Картинная галерея имени Дейнеки
• Курский соловей (символ города)

📊 <i>Характеристики:</i>
• Население: 450 тысяч человек
• Площадь: 208 км²
• Основан: 1032 год (первое упоминание)
• Климат: умеренно-континентальный
• География: расположен на Среднерусской возвышенности

🏭 <i>Экономика:</i>
• Крупный железнодорожный узел
• Развитое машиностроение
• Химическая промышленность
• Производство электротехники

🎭 <i>Культурные особенности:</i>
• Известен Курскими соловьями (особая порода певчих птиц)
• Проводится фестиваль "Соловьиная трель"
• Работает драматический театр имени Пушкина
• Развиты народные промыслы

📚 <i>Историческая значимость:</i>
Курск сыграл важную роль в истории России, особенно в годы Великой Отечественной войны. Курская битва стала переломным моментом в войне.""",
        "population": "450 тысяч человек",
        "rating": "⭐ 7.8/10"
    },

    "сочи": {
        "name": "Сочи",
        "description": """🏙️ <b>Сочи - крупнейший курортный город России</b>

📌 <i>Основная информация:</i>
• Расположен на черноморском побережье Кавказа
• Крупнейший по протяженности город России (145 км)
• Столица зимних Олимпийских игр 2014 года

🏛️ <i>Достопримечательности:</i>
• Олимпийский парк
• Дендрарий
• Ривьера-парк
• Красная Поляна (горнолыжный курорт)
• Сочинский национальный парк

📊 <i>Характеристики:</i>
• Население: 440 тысяч человек
• Площадь: 176 км²
• Основан: 1838 год как форт Александрия
• Климат: влажный субтропический
• Средняя температура летом: +24°C, зимой: +6°C

🏖️ <i>Курортная зона:</i>
• Более 200 санаториев и пансионатов
• Мацестинские сероводородные источники
• Галечные и песчаные пляжи
• Горно-климатическая станция "Красная Поляна"

🎭 <i>События:</i>
• Ежегодный кинофестиваль "Кинотавр"
• Формула-1 (Гран-при России)
• Музыкальные фестивали
• Спортивные соревнования международного уровня""",
        "population": "440 тысяч человек",
        "rating": "⭐ 8.9/10"
    }
}

# Файл для хранения избранных городов
FAV_FILE = "users.json"


def load_favorites():
    """Загрузка избранных городов из файла"""
    if os.path.exists(FAV_FILE):
        try:
            with open(FAV_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}


def save_favorites(data):
    """Сохранение избранных городов в файл"""
    try:
        with open(FAV_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except:
        pass


def add_favorite(user_id, city_name):
    """Добавить город в избранное пользователя"""
    favorites = load_favorites()
    user_id_str = str(user_id)

    if user_id_str not in favorites:
        favorites[user_id_str] = []

    if city_name not in favorites[user_id_str]:
        favorites[user_id_str].append(city_name)
        save_favorites(favorites)
        return True
    return False


def remove_favorite(user_id, city_name):
    """Удалить город из избранного пользователя"""
    favorites = load_favorites()
    user_id_str = str(user_id)

    if user_id_str in favorites and city_name in favorites[user_id_str]:
        favorites[user_id_str].remove(city_name)
        save_favorites(favorites)
        return True
    return False


def get_favorites(user_id):
    """Получить список избранных городов пользователя"""
    favorites = load_favorites()
    user_id_str = str(user_id)
    return favorites.get(user_id_str, [])


# Создаем клавиатуру с городами
def get_cities_keyboard():
    """Клавиатура с кнопками городов"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🏙️ Москва", callback_data="city_москва"),
                InlineKeyboardButton(text="🌉 СПб", callback_data="city_санкт-петербург")
            ],
            [
                InlineKeyboardButton(text="🕌 Казань", callback_data="city_казань"),
                InlineKeyboardButton(text="🎖️ Курск", callback_data="city_курск")
            ],
            [
                InlineKeyboardButton(text="🏖️ Сочи", callback_data="city_сочи")
            ],
            [
                InlineKeyboardButton(text="⭐ Мои избранные", callback_data="show_favorites")
            ]
        ]
    )
    return keyboard


# Создаем главную клавиатуру
def get_main_keyboard():
    """Главная клавиатура с командами"""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🏙️ Выбрать город")],
            [KeyboardButton(text="⭐ Избранные города")],
            [KeyboardButton(text="❓ Помощь")]
        ],
        resize_keyboard=True
    )
    return keyboard


# Команда /start
@dp.message(Command("start"))
async def start_command(message: Message):
    """Обработка команды /start"""
    welcome_text = """🏙️ <b>Добро пожаловать в бот "Города России"!</b>

Я расскажу вам о 5 интересных городах России:

1. <b>Москва</b> - столица России
2. <b>Санкт-Петербург</b> - северная столица
3. <b>Казань</b> - столица Татарстана
4. <b>Курск</b> - город воинской славы
5. <b>Сочи</b> - главный курорт России

📌 <i>Что можно сделать:</i>
• Выбрать город и узнать о нем подробно
• Добавить город в избранное
• Посмотреть список избранных городов

👇 <b>Нажмите "Выбрать город" или воспользуйтесь кнопками ниже!</b>"""

    await message.answer(
        welcome_text,
        parse_mode="HTML",
        reply_markup=get_main_keyboard()
    )


# Команда /help
@dp.message(Command("help"))
@dp.message(lambda message: message.text == "❓ Помощь")
async def help_command(message: Message):
    """Обработка команды помощи"""
    help_text = """📚 <b>Справка по использованию бота</b>

<b>Основные команды:</b>
/start - начать работу с ботом
/help - показать эту справку
/cities - показать список городов
/favorites - показать избранные города

<b>Кнопки:</b>
🏙️ Выбрать город - открыть список всех городов
⭐ Избранные города - показать ваши избранные города
❓ Помощь - показать справку

<b>Как добавить город в избранное:</b>
1. Выберите город из списка
2. В описании города нажмите кнопку "⭐ Добавить в избранное"
3. Чтобы удалить из избранного - нажмите "❌ Удалить из избранного"

<b>Доступные города:</b>
• Москва
• Санкт-Петербург  
• Казань
• Курск
• Сочи"""

    await message.answer(help_text, parse_mode="HTML")


# Команда /cities
@dp.message(Command("cities"))
@dp.message(lambda message: message.text == "🏙️ Выбрать город")
async def cities_command(message: Message):
    """Показать список городов для выбора"""
    cities_text = """🏙️ <b>Выберите город для просмотра информации:</b>

👇 <i>Нажмите на кнопку с названием города</i>

1. <b>Москва</b> - столица России
2. <b>Санкт-Петербург</b> - культурная столица  
3. <b>Казань</b> - город 1000-летней истории
4. <b>Курск</b> - город воинской славы
5. <b>Сочи</b> - курортная столица"""

    await message.answer(
        cities_text,
        parse_mode="HTML",
        reply_markup=get_cities_keyboard()
    )


# Команда /favorites
@dp.message(Command("favorites"))
@dp.message(lambda message: message.text == "⭐ Избранные города")
async def favorites_command(message: Message):
    """Показать избранные города пользователя"""
    user_id = message.from_user.id
    favorites = get_favorites(user_id)

    if not favorites:
        await message.answer(
            "⭐ <b>У вас пока нет избранных городов.</b>\n\n"
            "Чтобы добавить город в избранное:\n"
            "1. Выберите город из списка\n"
            "2. Нажмите кнопку '⭐ Добавить в избранное'\n\n"
            "👇 Нажмите 'Выбрать город' чтобы начать!",
            parse_mode="HTML",
            reply_markup=get_main_keyboard()
        )
        return

    # Формируем список избранных городов
    favorites_text = "⭐ <b>Ваши избранные города:</b>\n\n"

    for i, city_key in enumerate(favorites, 1):
        city = CITIES.get(city_key)
        if city:
            favorites_text += f"{i}. <b>{city['name']}</b>\n"
            favorites_text += f"   Население: {city['population']}\n"
            favorites_text += f"   Рейтинг: {city['rating']}\n\n"

    favorites_text += "Нажмите на название города ниже, чтобы посмотреть подробную информацию:"

    # Создаем клавиатуру с избранными городами
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])

    row = []
    for city_key in favorites:
        city = CITIES.get(city_key)
        if city:
            row.append(
                InlineKeyboardButton(
                    text=f"🏙️ {city['name']}",
                    callback_data=f"city_{city_key}"
                )
            )
            if len(row) == 2:
                keyboard.inline_keyboard.append(row)
                row = []

    if row:
        keyboard.inline_keyboard.append(row)

    keyboard.inline_keyboard.append([
        InlineKeyboardButton(
            text="⬅️ Назад к списку городов",
            callback_data="back_to_cities"
        )
    ])

    await message.answer(
        favorites_text,
        parse_mode="HTML",
        reply_markup=keyboard
    )


# Обработка выбора города
@dp.callback_query(lambda callback: callback.data.startswith("city_"))
async def show_city_info(callback: CallbackQuery):
    """Показать информацию о выбранном городе"""
    city_key = callback.data.replace("city_", "")
    city = CITIES.get(city_key)

    if not city:
        await callback.answer("Город не найден!")
        return

    user_id = callback.from_user.id
    favorites = get_favorites(user_id)
    is_favorite = city_key in favorites

    # Создаем клавиатуру для города
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])

    if is_favorite:
        # Если город в избранном - показываем кнопку удаления
        keyboard.inline_keyboard.append([
            InlineKeyboardButton(
                text="❌ Удалить из избранного",
                callback_data=f"remove_fav_{city_key}"
            )
        ])
    else:
        # Если не в избранном - показываем кнопку добавления
        keyboard.inline_keyboard.append([
            InlineKeyboardButton(
                text="⭐ Добавить в избранное",
                callback_data=f"add_fav_{city_key}"
            )
        ])

    keyboard.inline_keyboard.append([
        InlineKeyboardButton(
            text="🏙️ Другой город",
            callback_data="back_to_cities"
        ),
        InlineKeyboardButton(
            text="⭐ Избранные",
            callback_data="show_favorites"
        )
    ])

    # Формируем сообщение
    message_text = f"<b>{city['name']}</b>\n"
    message_text += f"Население: {city['population']}\n"
    message_text += f"Рейтинг: {city['rating']}\n\n"
    message_text += city['description']

    if is_favorite:
        message_text += "\n\n✅ <i>Этот город в вашем избранном</i>"

    await callback.message.edit_text(
        message_text,
        parse_mode="HTML",
        reply_markup=keyboard
    )
    await callback.answer()


# Добавление в избранное
@dp.callback_query(lambda callback: callback.data.startswith("add_fav_"))
async def add_to_favorites_handler(callback: CallbackQuery):
    """Добавить город в избранное"""
    city_key = callback.data.replace("add_fav_", "")
    user_id = callback.from_user.id

    success = add_favorite(user_id, city_key)

    if success:
        await callback.answer(f"✅ {CITIES[city_key]['name']} добавлен в избранное!")

        # Обновляем сообщение с информацией о городе
        city = CITIES[city_key]
        is_favorite = True

        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="❌ Удалить из избранного",
                    callback_data=f"remove_fav_{city_key}"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🏙️ Другой город",
                    callback_data="back_to_cities"
                ),
                InlineKeyboardButton(
                    text="⭐ Избранные",
                    callback_data="show_favorites"
                )
            ]
        ])

        message_text = f"<b>{city['name']}</b>\n"
        message_text += f"Население: {city['population']}\n"
        message_text += f"Рейтинг: {city['rating']}\n\n"
        message_text += city['description']
        message_text += "\n\n✅ <i>Этот город в вашем избранном</i>"

        await callback.message.edit_text(
            message_text,
            parse_mode="HTML",
            reply_markup=keyboard
        )
    else:
        await callback.answer("⚠️ Этот город уже в избранном!")


# Удаление из избранного
@dp.callback_query(lambda callback: callback.data.startswith("remove_fav_"))
async def remove_from_favorites_handler(callback: CallbackQuery):
    """Удалить город из избранного"""
    city_key = callback.data.replace("remove_fav_", "")
    user_id = callback.from_user.id

    success = remove_favorite(user_id, city_key)

    if success:
        await callback.answer(f"❌ {CITIES[city_key]['name']} удален из избранного")

        # Обновляем сообщение с информацией о городе
        city = CITIES[city_key]
        is_favorite = False

        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⭐ Добавить в избранное",
                    callback_data=f"add_fav_{city_key}"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🏙️ Другой город",
                    callback_data="back_to_cities"
                ),
                InlineKeyboardButton(
                    text="⭐ Избранные",
                    callback_data="show_favorites"
                )
            ]
        ])

        message_text = f"<b>{city['name']}</b>\n"
        message_text += f"Население: {city['population']}\n"
        message_text += f"Рейтинг: {city['rating']}\n\n"
        message_text += city['description']

        await callback.message.edit_text(
            message_text,
            parse_mode="HTML",
            reply_markup=keyboard
        )


# Показать избранные
@dp.callback_query(lambda callback: callback.data == "show_favorites")
async def show_favorites_handler(callback: CallbackQuery):
    """Показать избранные города"""
    user_id = callback.from_user.id
    favorites = get_favorites(user_id)

    if not favorites:
        await callback.message.edit_text(
            "⭐ <b>У вас пока нет избранных городов.</b>\n\n"
            "Чтобы добавить город в избранное:\n"
            "1. Выберите город из списка\n"
            "2. Нажмите кнопку '⭐ Добавить в избранное'\n\n"
            "👇 Нажмите кнопку ниже, чтобы выбрать город:",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(
                    text="🏙️ Выбрать город",
                    callback_data="back_to_cities"
                )]
            ])
        )
        return

    # Формируем список избранных городов
    favorites_text = "⭐ <b>Ваши избранные города:</b>\n\n"

    for i, city_key in enumerate(favorites, 1):
        city = CITIES.get(city_key)
        if city:
            favorites_text += f"{i}. <b>{city['name']}</b>\n"
            favorites_text += f"   Население: {city['population']}\n"
            favorites_text += f"   Рейтинг: {city['rating']}\n\n"

    favorites_text += "Нажмите на название города, чтобы посмотреть подробную информацию:"

    # Создаем клавиатуру с избранными городами
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])

    row = []
    for city_key in favorites:
        city = CITIES.get(city_key)
        if city:
            row.append(
                InlineKeyboardButton(
                    text=f"🏙️ {city['name']}",
                    callback_data=f"city_{city_key}"
                )
            )
            if len(row) == 2:
                keyboard.inline_keyboard.append(row)
                row = []

    if row:
        keyboard.inline_keyboard.append(row)

    keyboard.inline_keyboard.append([
        InlineKeyboardButton(
            text="⬅️ Назад к списку городов",
            callback_data="back_to_cities"
        )
    ])

    await callback.message.edit_text(
        favorites_text,
        parse_mode="HTML",
        reply_markup=keyboard
    )


# Вернуться к списку городов
@dp.callback_query(lambda callback: callback.data == "back_to_cities")
async def back_to_cities_handler(callback: CallbackQuery):
    """Вернуться к списку городов"""
    cities_text = """🏙️ <b>Выберите город для просмотра информации:</b>

👇 <i>Нажмите на кнопку с названием города</i>

1. <b>Москва</b> - столица России
2. <b>Санкт-Петербург</b> - культурная столица  
3. <b>Казань</b> - город 1000-летней истории
4. <b>Курск</b> - город воинской славы
5. <b>Сочи</b> - курортная столица"""

    await callback.message.edit_text(
        cities_text,
        parse_mode="HTML",
        reply_markup=get_cities_keyboard()
    )


# Обработка остальных сообщений
@dp.message()
async def handle_other_messages(message: Message):
    """Обработка других сообщений"""
    await message.answer(
        "Я не понимаю эту команду. Используйте кнопки меню или /help",
        reply_markup=get_main_keyboard()
    )


# Запуск бота
async def main():
    """Основная функция запуска бота"""
    print("Бот запускается...")

    # Пропускаем накопившиеся апдейты
    await bot.delete_webhook(drop_pending_updates=True)

    # Запускаем polling
    await dp.start_polling(bot)


# Точка входа
if __name__ == "__main__":
    import asyncio

    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")