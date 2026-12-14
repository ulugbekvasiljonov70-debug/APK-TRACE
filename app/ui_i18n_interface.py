"""Yangi interfeys matnlari: o'zbekcha -> (ruscha, inglizcha)."""

INTERFACE_TRANSLATIONS = {
    "Kursantlar": ("Курсанты", "Analysts"),
    "Menyu": ("Меню", "Menu"),
    "Reyting": ("Рейтинг", "Rating"),
    "Jamoa": ("Команда", "Team"),
    "Ma'lumot": ("Информация", "Information"),
    "Boshqaruv": ("Управление", "Management"),
    "Asosiy menyu": ("Главное меню", "Main menu"),
    "Menyuni yopish": ("Закрыть меню", "Close menu"),
    "Olindi": ("Взято", "Taken"),
    "Tahlil": ("Анализ", "Analysis"),
    "Qabul": ("Принятие", "Acceptance"),
    "Ish bosqichlari": ("Этапы работы", "Work stages"),
    "Yuborishdan oldin": ("Перед отправкой", "Before sending"),
    "APK turi tanlangan": ("Тип APK выбран", "APK type selected"),
    "Kamida bitta topilma bor": ("Есть хотя бы одна находка", "At least one finding added"),
    "Izoh yozilgan (ixtiyoriy)": ("Есть заметка (необязательно)", "Note written (optional)"),
    "APK ichi bo'shmi?": ("APK пустой?", "Is the APK empty?"),
    "Tahlil qiladigan narsa bo'lmasa, shu tugmani bosing.": (
        "Нажмите, если анализировать нечего.", "Press this if there is nothing to analyse."),
    "Saqlanmoqda...": ("Сохраняется...", "Saving..."),
    "Avtomatik saqlandi": ("Сохранено автоматически", "Saved automatically"),
    "Saqlanmadi. «Saqlash» tugmasini bosing.": ("Не сохранено. Нажмите «Сохранить».", "Not saved. Press Save."),
    "Ixcham ko'rinish": ("Компактный вид", "Compact view"),
    "Belgilash": ("Выбрать", "Select"),
    "Hammasini belgilash": ("Выбрать все", "Select all"),
    "Belgilandi": ("Выбрано", "Selected"),
    "Xodimni tanlang": ("Выберите сотрудника", "Choose an employee"),
    "Biriktirish": ("Назначить", "Assign"),
    "{count} ta ish biriktirildi.": ("Назначено работ: {count}.", "Works assigned: {count}."),
    "Ishlarni belgilang (bir martada ko'pi bilan {count} ta).": (
        "Выберите работы (не более {count} за раз).", "Select works (at most {count} at a time)."),
    "Filtrni olib tashlash": ("Убрать фильтр", "Remove filter"),
    "Qidiruvga o'tish: /": ("Перейти к поиску: /", "Jump to search: /"),
    "hozirgina": ("только что", "just now"),
    "{count} daqiqa oldin": ("{count} мин. назад", "{count} min ago"),
    "{count} soat oldin": ("{count} ч. назад", "{count} h ago"),
    "{count} kun oldin": ("{count} дн. назад", "{count} d ago"),
    "Filtrlarni tozalash": ("Очистить фильтры", "Clear filters"),
    "Yangi APKlar botdan kelganda shu yerda chiqadi.": (
        "Новые APK появятся здесь после отправки ботом.", "New APKs appear here when the bot sends them."),
    "Kursant «Bu bo'sh» tugmasini bosgan ishlar shu yerda chiqadi.": (
        "Здесь появятся работы, отмеченные как пустые.", "Works marked as empty appear here."),
    "Kursant ish yuborganda u shu yerda chiqadi.": (
        "Работы появятся здесь после отправки.", "Works appear here once they are sent."),
    "Barcha ishlarni ko'rish": ("Посмотреть все работы", "View all works"),
    "Yuqoridagi tugma orqali yangi kursant qo'shing.": (
        "Добавьте нового курсанта кнопкой выше.", "Add a new analyst with the button above."),
    "Botdan kelgan APKlar va ularning tahlil holati.": (
        "APK от бота и состояние их анализа.", "APKs from the bot and their analysis status."),
    "Ichi bo'sh chiqqan APKlar. Xato bo'lsa, ishni ochib qaytaring.": (
        "Пустые APK. При ошибке откройте работу и верните её.", "Empty APKs. If one is wrong, open it and restore it."),
    "Kelgan ishlarni Chilonzor xodimlariga biriktiring.": (
        "Назначьте работы сотрудникам Чиланзара.", "Assign incoming works to Chilonzor employees."),
    "Sizga biriktirilgan ishlar. {hours} soatdan oshgani qizil.": (
        "Назначенные вам работы. Дольше {hours} ч. — красным.", "Your works. Over {hours} hours is shown in red."),
    "Tartib jami ball bo'yicha, rang esa ish sifati bo'yicha.": (
        "Порядок — по баллам, цвет — по качеству.", "Ordered by points, coloured by quality."),
    "Bo'limlar, ularning adminlari va xodimlari.": (
        "Отделы, их администраторы и сотрудники.", "Departments, their admins and employees."),
    "Tizim rollarini belgilovchi guruhlar o'zgartirilmaydi.": (
        "Группы системных ролей нельзя менять.", "System role groups cannot be changed."),
    "Aniqlangan shaxslar": ("Установленные лица", "Identified people"),
    "Aniqlangan shaxs": ("Установленное лицо", "Identified person"),
    "Rasm": ("Фото", "Photo"),
    "Telefon raqam": ("Номер телефона", "Phone number"),
    "Telefon raqam va Telegram ID": ("Телефон и Telegram ID", "Phone and Telegram ID"),
    "Shaxsiy ma'lumotlar": ("Личные данные", "Personal details"),
    "F.I.Sh., tug'ilgan sana, manzil va boshqalar": ("ФИО, дата рождения, адрес и другое", "Full name, birth date, address and more"),
    "Shaxs ma'lumotini yuborish": ("Отправить данные", "Send details"),
    "Shaxs aniqlangach, ma'lumotlarini shu yerdan yuboring.": ("Когда лицо установлено, отправьте данные здесь.", "Once a person is identified, send their details here."),
    "Hozircha shaxs ma'lumoti yuborilmagan.": ("Данные пока не отправлены.", "No details sent yet."),
    "Rasm yo'q": ("Нет фото", "No photo"),
    "JPG, PNG yoki WEBP, 10 MB gacha": ("JPG, PNG или WEBP, до 10 МБ", "JPG, PNG or WEBP, up to 10 MB"),
    "Rasm hajmi 10 MB dan oshmasin.": ("Фото не должно превышать 10 МБ.", "The photo must be at most 10 MB."),
    "Faqat JPG, PNG yoki WEBP rasm yuklang.": ("Загрузите фото JPG, PNG или WEBP.", "Upload a JPG, PNG or WEBP photo."),
    "Telefon raqam noto'g'ri yozilgan.": ("Неверный номер телефона.", "The phone number is not valid."),
    "Telefon raqam yoki Telegram ID dan kamida bittasini kiriting.": ("Укажите телефон или Telegram ID.", "Enter a phone number or a Telegram ID."),
    "Faqat OSINT kursant shaxs ma'lumotini yuborishi mumkin.": ("Отправлять данные может только курсант OSINT.", "Only an OSINT analyst can send these details."),
    "Shaxs ma'lumoti yuborildi.": ("Данные отправлены.", "Details sent."),
}
