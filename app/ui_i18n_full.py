"""Interfeysning qolgan matnlari. Har qator: o'zbekcha | ruscha | inglizcha.

Inglizchasi bo'sh qator: inglizcha matn ui_i18n_en.py da bor.
Bu yerdagi matnlar faqat boshqa lug'atlarda yo'q tarjimalarni to'ldiradi.
"""

_ROWS = r"""
APK tahlil|Анализ APK|APK analysis
Tungi rejim|Тёмная тема|Dark mode
Kunduzgi rejim|Светлая тема|Light mode
Akademiya|Академия|
APK ishlar|Работы APK|APK works
Tuzatish uchun qaytarilgan|Возвращено на доработку|Returned for correction
Olinmagan yangi APK|Новые невзятые APK|New unclaimed APKs
Bo'sh APKlar|Пустые APK|Empty APKs
Ko'rib chiqish|Проверка|Review
Qaror kutmoqda|Ожидает решения|Awaiting decision
Chilonzor jamoasi|Команда Чиланзара|
Statistika|Статистика|Statistics
Bekor qilish|Отмена|Cancel
A'zolar|Участники|Members
Tahrirlash|Изменить|Edit
O'chirish|Удалить|Delete
Bugun|Сегодня|Today
Kecha|Вчера|Yesterday
Xabar o'chirilsinmi?|Удалить сообщение?|Delete this message?
Mikrofonga ruxsat berilmadi.|Нет доступа к микрофону.|Microphone access was denied.
Fayl hajmi {size} MB dan oshmasligi kerak.|Размер файла не должен превышать {size} МБ.|The file must not exceed {size} MB.
Suhbat yoki foydalanuvchini qidiring|Поиск чата или пользователя|Search for a chat or user
Suhbat|Чат|Chat
Orqaga|Назад|Back
Hali xabar yo'q. Birinchi bo'lib yozing!|Сообщений пока нет. Напишите первым!|No messages yet. Be the first to write!
Emoji|Эмодзи|Emoji
Fayl biriktirish|Прикрепить файл|Attach a file
Xabar yozing...|Напишите сообщение...|Write a message...
Ovozli xabar|Голосовое сообщение|Voice message
Bu kanalga tizim avtomatik yozadi.|В этот канал автоматически пишет система.|The system posts to this channel automatically.
E'lonlarni faqat administrator yuboradi.|Объявления отправляет только администратор.|Only the administrator posts announcements.
Suhbatni tanlang|Выберите чат|Select a chat
Chapdan suhbatni oching yoki qidiruv orqali istalgan foydalanuvchiga yozing.|Откройте чат слева или найдите пользователя через поиск.|Open a chat on the left or use search to message any user.
Ruxsat yo'q|Нет доступа|No access
OSINT kursant|Курсант OSINT|OSINT analyst
Hisobingizga hali rol berilmagan|Вашей учётной записи ещё не назначена роль|Your account has no role yet
Siz OSINT kursant sifatida biriktirilgansiz. APK tahlil bo'limi ushbu hisob uchun ochiq emas.|Вы назначены курсантом OSINT. Раздел анализа APK для этой учётной записи закрыт.|
Administrator sizni kursant qilib qo'shgach yoki MVD / Chilonzor guruhiga biriktirgach, APK tahlil bo'limi ochiladi.|Раздел анализа APK откроется, когда администратор добавит вас курсантом или в группу МВД / Чиланзар.|APK analysis opens once the administrator adds you as an analyst or to an MVD / Chilonzor group.
Muammo bo'lsa administratorga murojaat qiling.|При проблемах обратитесь к администратору.|If you have a problem, contact the administrator.
Barcha xizmat hisoblari. Kursant rolini «Kursantlar» bo'limida bering.|Все служебные учётные записи. Роль курсанта назначается в разделе «Курсанты».|All service accounts. Assign the analyst role in the Analysts section.
Sizning hisobingiz.|Ваша учётная запись.|Your account.
Natija|Результат|Result
Rol|Роль|Role
Foydalanuvchi topilmadi.|Пользователь не найден.|User not found.
O'qildi|Прочитано|Read
Yuborildi|Отправлено|Sent
Amallar|Действия|Actions
Xizmat hisobingiz bilan kiring.|Войдите со служебной учётной записью.|Sign in with your service account.
API kalitlari|Ключи API|API keys
Bot APK ni shu kalit bilan yuboradi. Kalit MVD hisobiga bog'lanadi va yozuvlarda manba sifatida ko'rinadi.|Бот отправляет APK с этим ключом. Ключ привязан к учётной записи МВД и виден как источник.|The bot sends APKs with this key. The key is linked to an MVD account and shown as the source.
Yangi kalit|Новый ключ|New key
Kalitni hozir nusxalab oling - u qayta ko'rsatilmaydi.|Скопируйте ключ сейчас — больше он не будет показан.|Copy the key now - it will not be shown again.
Nusxalash|Копировать|Copy
Nusxalandi|Скопировано|Copied
Yangi kalit yaratish|Создание нового ключа|Create a new key
Kalit yaratish|Создать ключ|Create key
Botni ulash|Подключение бота|Connect the bot
Nomi|Название|Name
MVD hisobi|Учётная запись МВД|MVD account
Kalit boshi|Начало ключа|Key prefix
Oxirgi so'rov|Последний запрос|Last request
Faol|Активен|
O'chirilgan|Отключён|Disabled
O'chirib qo'yish|Отключить|Disable
Yoqish|Включить|Enable
API kaliti butunlay o'chirilsinmi? Bot bu kalit bilan yubora olmay qoladi.|Удалить ключ API навсегда? Бот больше не сможет отправлять с ним.|Delete this API key permanently? The bot will no longer be able to use it.
Hali kalit yaratilmagan.|Ключей пока нет.|No keys yet.
Xodim ishlarining tarixi|История работ сотрудника|
Xodim ishtirok etgan APK ishlar va ularning to'liq tarixi.|Работы APK с участием сотрудника и их полная история.|
Jamoaga qaytish|Вернуться к команде|
APK / havola|APK / ссылка|
Kursant|Курсант|Analyst
Topilmalar|Находки|Findings
Oxirgi o'zgarish|Последнее изменение|
IP / Domen / TG|IP / Домен / TG|IP / Domain / TG
Ish tarixi va ma'lumotlarini ochish|Открыть историю и данные работы|
Xodim ishtirok etgan ishlar hozircha yo'q.|Работ с участием сотрудника пока нет.|
Jamoa o'rtachasi|Среднее по команде|
Oxirgi 30 kunda qabul qilingan ishlar|Принятые работы за последние 30 дней|
Bo'limlar|Отделы|
Chilonzor boshqaruv tuzilmasi|Структура управления Чиланзара|
Chilonzor admin 01|Админ Чиланзара 01|
Chilonzor admin 02|Админ Чиланзара 02|
Chilonzor admin 03|Админ Чиланзара 03|
Chilonzor Oper|Чиланзар Опер|
Chilonzor Hub|Чиланзар Hub|
Mas'ul admin tayinlanmagan|Ответственный админ не назначен|
qabul qilingan ish|принятых работ|
Hozircha xodim qo'shilmagan|Сотрудников пока нет|
Admin jamoalari topilmadi.|Команды админов не найдены.|
Jamoaga biriktirilmagan xodimlar|Сотрудники без команды|
Yangi xodim qo'shish|Добавить нового сотрудника|
Xodim yaratish|Создать сотрудника|
Mavjud xodimni jamoaga qo'shish|Добавить существующего сотрудника в команду|
Jamoaga biriktirish|Закрепить за командой|
Davr|Период|
kun|дн.|
Word hisobotini yuklab olish|Скачать отчёт Word|
Dashboard metrikalari|Показатели панели|
Jami|Всего|Total
Tanlangan davrda harakat bo'lmagan.|В выбранном периоде активности нет.|
Soni|Количество|Count
Qarorlar taqsimoti|Распределение решений|
Ishlar holati|Статус работ|
Barcha vaqt|Всё время|
qaror|решений|
ish|работ|
Kursantlar faoliyati|Активность курсантов|
Faol ishlar va yakunlangan tahlillar|Активные работы и завершённые анализы|
Rang izohi|Обозначения цветов|Colour legend
Qabul qilingan|Принято|Accepted
Qaytarilgan|Возвращено|Returned
Kursantlar topilmadi.|Курсанты не найдены.|
Eng ko'p yuborgan manbalar|Самые активные источники|
Manba ma'lumoti yo'q.|Нет данных об источниках.|
Eng eski yuborilgan ishlar birinchi ko'rsatiladi|Сначала показаны самые старые отправленные работы|
Navbatni ochish|Открыть очередь|
Ko'rib chiqish navbati bo'sh.|Очередь проверки пуста.|
Qaytarish izohi va ish holati|Причина возврата и статус работы|
Ishlarimni ochish|Открыть мои работы|
Hozircha qaytarilgan ish yo'q.|Возвращённых работ пока нет.|
So'nggi qarorlar|Последние решения|Recent decisions
Eng yangilari birinchi|Сначала новые|Newest first
Hozircha qaror yo'q.|Решений пока нет.|No decisions yet.
Topilmalar tarkibi|Состав находок|
Tahlillarga kiritilgan qiymatlar|Значения, внесённые в анализы|
Takrorlangan topilmalar|Повторяющиеся находки|Repeated findings
APK|APK|APK
Takrorlangan qiymatlar hozircha topilmadi.|Повторяющихся значений пока нет.|
So'nggi harakatlar|Последние действия|
Tizimdagi oxirgi o'zgarishlar|Последние изменения в системе|
Tizim|Система|
Hozircha harakatlar yo'q.|Действий пока нет.|
Kursant turlari shu yerda boshqariladi; APK ishlarini faqat APK kursantlar oladi.|Здесь управляют типами курсантов; работы APK берут только курсанты APK.|
Kursant qo'shish|Добавить курсанта|Add analyst
Turi|Тип|
Tartib|Порядок|Order
Olgan ishlari|Взятые работы|Claimed works
APK kursant|Курсант APK|
Faolsiz|Неактивен|Inactive
Kursant ro'yxatdan olib tashlansinmi? Unga biriktirilgan ishlar saqlanadi.|Убрать курсанта из списка? Закреплённые работы сохранятся.|Remove this analyst from the list? Their assigned works will be kept.
Mos kursant topilmadi.|Подходящих курсантов нет.|No matching analysts.
Akademiyaga yuborilgan topshiriqlar|Задания, отправленные в Академию|
Yuborilgan topshiriqlar OSINT kursantlar jadvalida ko'rinadi.|Отправленные задания видны в таблице курсантов OSINT.|
OSINT ballari|Баллы OSINT|
Yangi topshiriq|Новое задание|New task
Akademiyaga yuborish|Отправить в Академию|
Boshlang'ich ma'lumotlar|Исходные данные|
Telegram ID|Telegram ID|Telegram ID
Qiymat|Значение|
Ishni olish|Взять работу|
Operator izohi|Комментарий оператора|
Natijalarni operatorga yuborish|Отправить результаты оператору|
OSINT natijalari|Результаты OSINT|
Ko'rib chiqish uchun olish|Взять на проверку|
Ishni olgan operator|Оператор, взявший работу|
Ma'lumot foydali|Информация полезна|
Tasdiqlash va 10 ball berish|Подтвердить и начислить 10 баллов|
Qaytarish sababi|Причина возврата|
Kursantga qaytarish|Вернуть курсанту|
Tasdiqlandi|Подтверждено|
OSINT kursantga 10 ball berildi.|Курсанту OSINT начислено 10 баллов.|
Hozircha Akademiyaga topshiriq yuborilmagan.|В Академию заданий пока не отправлено.|
Kursantlar reytingi|Рейтинг курсантов|Analyst rating
Jami ball|Всего баллов|Total points
O'rtacha ball|Средний балл|Average score
Sifat|Качество|Quality
Siz|Вы|You
Faol APK kursantlar topilmadi.|Активные курсанты APK не найдены.|No active APK analysts found.
Ko'rib chiqish navbati|Очередь проверки|Review queue
Oxirgi qarorlar|Последние решения|Latest decisions
Qabul qilindi|Принято|Accepted
Qaytarildi|Возвращено|Returned
Qaror kutayotgan ishlar|Работы, ожидающие решения|Works awaiting a decision
Chilonzor xodimi|Сотрудник Чиланзара|
IP / domen / Telegram ID|IP / домен / Telegram ID|IP / domain / Telegram ID
Yuborilgan|Отправлено|Sent
Kutish|Ожидание|Waiting
Yuklab olish|Скачать|Download
qaytarilgan|возвращено|returned
APK turi|Тип APK|APK type
Havolani ochish|Открыть ссылку|
APK faylini yuklab olish|Скачать файл APK|
Ko'rib chiqishni kutayotgan ish yo'q.|Нет работ, ожидающих проверки.|No works are awaiting review.
so'nggi 50 ta|последние 50|last 50
Qaror|Решение|Decision
Kim|Кто|Who
Qachon|Когда|When
Izoh|Комментарий|Note
Jadval|Таблица|Table
Ish qaytarib berilsinmi? Boshqa kursant olishi mumkin bo'ladi.|Отказаться от работы? Её сможет взять другой курсант.|Release this work? Another analyst will be able to claim it.
Qaytarib berish|Отказаться|Release
Tahlil izohi saqlanmagan. Izohsiz yuborilsinmi?|Заметка анализа не сохранена. Отправить без неё?|The analysis note is not saved. Send without it?
Avval APK turini tanlang va kamida bitta qiymat kiriting|Сначала выберите тип APK и введите хотя бы одно значение|First select the APK type and enter at least one value
Chilonzorga yuborish|Отправить в Чиланзар|Send to Chilonzor
Tahlilga qaytarish|Вернуть на анализ|Return to analysis
Hali hech kimga biriktirilmagan|Пока никому не назначено|Not assigned to anyone yet
Kelgan|Поступило|Received
marta|раз|times
APK fayl va ish butunlay o'chirilsinmi?|Удалить файл APK и работу навсегда?|Permanently delete the APK file and the work?
Bu fayl zararli bo'lishi mumkin. Faqat himoyalangan muhitda (virtual mashina, emulyator) oching.|Файл может быть вредоносным. Открывайте только в защищённой среде (виртуальная машина, эмулятор).|This file may be malicious. Open it only in a safe environment (virtual machine, emulator).
Bu APK ichi bo'sh deb belgilangan va «Bo'sh APKlar» bo'limida turibdi.|Этот APK отмечен как пустой и находится в разделе «Пустые APK».|This APK is marked as empty and is in the Empty APKs section.
Chilonzor kamchiliklarni yozdi|Чиланзар указал недостатки|Chilonzor listed the shortcomings
Chilonzor bahosi|Оценка Чиланзара|Chilonzor score
Chilonzor xodimiga biriktirish|Назначить сотруднику Чиланзара|
Hozir biriktirilgan|Сейчас назначено|
Chilonzor guruhida biriktirish mumkin bo'lgan faol xodim topilmadi.|В группе Чиланзар нет активных сотрудников для назначения.|
Chilonzor qarori|Решение Чиланзара|Chilonzor decision
Qaytarishda kamchiliklarni yozish shart|При возврате обязательно укажите недостатки|Shortcomings are required when returning
Kursantga ball (qabul qilishda majburiy)|Балл курсанту (обязательно при принятии)|Analyst score (required when accepting)
1-3: ko'p kamchilik · 4-6: qoniqarli · 7-8: yaxshi · 9-10: a'lo|1-3: много недостатков · 4-6: удовлетворительно · 7-8: хорошо · 9-10: отлично|1-3: many shortcomings · 4-6: satisfactory · 7-8: good · 9-10: excellent
Qaytarish|Вернуть|Return
Qabul qilish|Принять|Accept
Botdan kelgan ma'lumot|Данные от бота|Data from the bot
Manba turi|Тип источника|
Yuborgan profil|Профиль отправителя|Sender profile
Guruh turi|Тип группы|Group type
MVD hash qiymati|Хеш МВД|
MVDdagi yaratilgan vaqt|Время создания в МВД|
Bu havola oldin ham kelgan|Эта ссылка уже поступала|
Bu fayl oldin ham kelgan|Этот файл уже поступал|This file was received before
Oldingi topilmalarni ko'chirish|Скопировать прежние находки|Copy earlier findings
Chilonzorga yuborishdan oldin tanlash shart|Обязательно выберите перед отправкой в Чиланзар|Required before sending to Chilonzor
— APK turini tanlang —|— Выберите тип APK —|— Select the APK type —
APK ichi bo'shmi? Ish «Bo'sh APKlar» bo'limiga o'tadi.|APK пустой? Работа перейдёт в раздел «Пустые APK».|Is the APK empty? The work will move to Empty APKs.
APK ichi bo'sh - tahlil qilinadigan narsa yo'q|APK пустой — анализировать нечего|The APK is empty - nothing to analyse
Bu bo'sh|Пустой|It is empty
APK turi hali tanlanmagan.|Тип APK ещё не выбран.|The APK type is not selected yet.
Boshqa APK larda ham uchragan|Встречается и в других APK|Also found in other APKs
Qiymat o'chirilsinmi?|Удалить значение?|Delete this value?
Hali topilma kiritilmagan.|Находок пока нет.|No findings yet.
Misollar faqat yo'l-yo'riq uchun. Qiymatni maydonga yozib, Qo'shish tugmasini bosing; saqlangach, Chilonzorga yuborish ochiladi.|Примеры только для подсказки. Введите значение и нажмите «Добавить»; после сохранения откроется отправка в Чиланзар.|
Qo'shish|Добавить|Add
Tahlil izohi|Заметка анализа|Analysis note
Saqlanmagan o'zgarish bor|Есть несохранённые изменения|Unsaved changes
Ish tarixi|История работы|Work history
Biriktirilgan xodim|Назначенный сотрудник|
Barcha ishlar|Все работы|All works
Hali birorta kursant qo'shilmagan - ishlarni olish uchun kursant kerak.|Курсанты ещё не добавлены — без них некому брать работы.|No analysts yet - an analyst is needed to claim works.
APK fayl|Файл APK|APK file
Topilma|Находка|Finding
takror|повтор|repeat
Davom ettirish|Продолжить|
Ishni ochish|Открыть работу|
Qidiruv bo'yicha APK topilmadi.|По запросу APK не найдены.|No APKs match your search.
Hozircha APK yo'q.|APK пока нет.|No APKs yet.
IP manzil|IP-адрес|IP address
Domen|Домен|Domain
Telegram ID va unga bog'langan qiymatlar|Telegram ID и связанные значения|
Qatorni olib tashlash|Убрать строку|
Yana qator qo'shish|Добавить ещё строку|
Sahifalar|Страницы|Pages
Oldingi|Назад|Previous
Keyingi|Далее|Next
Qidirish...|Поиск...|Search...
Hammasi|Все|All
Olinmaganlar|Невзятые|Unclaimed
Kunlik qarorlar soni|Решений в день|
Kunlik yuborilgan tahlillar|Отправлено анализов в день|
Kunlik kelgan APK soni|Поступило APK в день|
Noma'lum manba|Неизвестный источник|
{count} kun|{count} дн.|
{count} soat|{count} ч.|
{count} daqiqa|{count} мин.|
Ko'rib chiqish navbatida|В очереди проверки|In review queue
qaror kutilmoqda|ожидается решение|
Kechikkan ishlar|Просроченные работы|
48 soatdan ko'p kutilgan|ожидание более 48 часов|
Davrda qarorlar|Решения за период|
qabul qilingan yoki qaytarilgan|принято или возвращено|
Qabul qilish darajasi|Доля принятых|
tanlangan davr bo'yicha|за выбранный период|
O'rtacha ko'rib chiqish|Среднее время проверки|
yuborilgandan qarorgacha|от отправки до решения|
Bugungi qarorlar|Решения за сегодня|Today's decisions
bugun qabul yoki qaytarilgan|сегодня принято или возвращено|accepted or returned today
Qaytarilganlar|Возвращённые|Returned
Menga biriktirilgan|Назначенные мне|
barcha ishlar|все работы|
Tahlil va tuzatish|Анализ и доработка|
davom ettirish kerak|нужно продолжить|
Ko'rib chiqilmoqda|На проверке|Under review
Chilonzordan javob kutilmoqda|ожидается ответ Чиланзара|
yakunlangan tahlillar|завершённые анализы|
Yangi ishlar|Новые работы|
olish mumkin|можно взять|
Tuzatish uchun qaytarilgan ishlar|Работы, возвращённые на доработку|
Jami kelgan APK|Всего поступило APK|
barcha manbalardan|из всех источников|
Davrda kelgan|Поступило за период|
tanlangan sana oralig'ida|в выбранном интервале дат|
Yangi navbatda|Новые в очереди|
kursant olishini kutmoqda|ожидают курсанта|
Takroriy fayllar|Повторные файлы|
SHA-256 mos kelgan|совпал SHA-256|
Havolalar|Ссылки|
qabul qilingan havolalar|полученные ссылки|
APK yuborgan manbalar|Источники APK|
Jami APK|Всего APK|
barcha holatlar|все статусы|
Tahlilda|На анализе|
kursantlar ishlamoqda|курсанты работают|
Chilonzor navbatida|В очереди Чиланзара|
Admin dashboardi|Панель администратора|
MVD dashboardi|Панель МВД|
Chilonzor dashboardi|Панель Чиланзара|
Kursant dashboardi|Панель курсанта|
Tizimning umumiy ko'rsatkichlari va ish jarayonini kuzating.|Следите за общими показателями системы и ходом работы.|
Kelgan APKlar, manbalar va tahlil natijalarini kuzating.|Следите за поступившими APK, источниками и результатами анализа.|
Ko'rib chiqish navbati va qarorlar samaradorligini kuzating.|Следите за очередью проверки и эффективностью решений.|
O'zingizga biriktirilgan ishlar va tahlil natijalarini kuzating.|Следите за своими работами и результатами анализа.|
IP manzili|IP-адрес|IP address
Har qatorda bittadan IP manzil. Misol: 192.168.1.10 yoki 203.0.113.5:8080.|По одному IP-адресу в строке. Пример: 192.168.1.10 или 203.0.113.5:8080.|
Har qatorda bittadan domen. Misol: example.com.|По одному домену в строке. Пример: example.com.|
Har qatorda bittadan raqamli ID yoki @username. Misol: 5907562354 yoki @username.|По одному числовому ID или @username в строке. Пример: 5907562354 или @username.|
Kamida bitta qiymat kiriting.|Введите хотя бы одно значение.|Enter at least one value.
Qanday tahlil qilindi, qayerdan topildi...|Как проведён анализ, где найдено...|How it was analysed, where it was found...
Izoh / kamchiliklar|Комментарий / недостатки|Note / shortcomings
Qaytarishda kamchiliklarni yozing|При возврате укажите недостатки|List the shortcomings when returning
Jamoani tanlang|Выберите команду|Select a team
Chilonzor|Чиланзар|Chilonzor
Mavjud xodim|Существующий сотрудник|
Masalan: 1-guruh|Например: группа 1|For example: group 1
{row}-qatorda Telegram ID va qiymat ikkalasini ham to'ldiring.|В строке {row} заполните и Telegram ID, и значение.|
Telegram ID 100, qiymat esa 255 belgidan oshmasin.|Telegram ID — до 100 символов, значение — до 255.|
Kamida bitta Telegram ID va qiymat juftini kiriting.|Введите хотя бы одну пару Telegram ID и значения.|
Sarlavha|Заголовок|
Masalan: Telegram bot|Например: Telegram-бот|For example: Telegram bot
Bot yuborgan hamma yozuvlarda manba sifatida shu MVD ko'rinadi.|Это МВД указывается источником во всех записях бота.|This MVD is shown as the source of every record the bot sends.
Bo'sh qoldirilsa "Guruhsiz" bo'ladi.|Если оставить пустым, будет «Без группы».|If left empty, it becomes "No group".
Yangi|Новый|New
OSINT kursant ish boshladi|Курсант OSINT начал работу|
Operator ko'rishini kutmoqda|Ожидает проверки оператором|
Operator ishni ko'rib chiqmoqda|Оператор проверяет работу|
Kursantga qaytarildi|Возвращено курсанту|
Yuborgan|Отправитель|Sender
Ko'rib chiqqan operator|Проверивший оператор|Reviewing operator
Ball berildi|Балл начислен|Points awarded
Akademiya topshirig'i|Задание Академии|Academy task
Akademiya topshiriqlari|Задания Академии|Academy tasks
Topshiriq|Задание|Task
Telegram ID va qiymat|Telegram ID и значение|Telegram ID and value
Telegram ID va qiymatlar|Telegram ID и значения|Telegram IDs and values
OSINT natijasi|Результат OSINT|OSINT result
API kaliti|Ключ API|API key
Bo'sh|Пустой|Empty
hech kim olmagan|никто не взял|unclaimed
kursant tahlil qilmoqda|курсант анализирует|analyst is working on it
Chilonzor ko'rib chiqmoqda|Чиланзар проверяет|Chilonzor is reviewing
kamchilik bor, kursant tuzatadi|есть недостатки, курсант исправляет|has shortcomings, the analyst will fix them
Chilonzor tasdiqladi|Чиланзар утвердил|approved by Chilonzor
APK ichi bo'sh, tahlil qilinmaydi|APK пустой, анализ не нужен|the APK is empty, no analysis needed
Bank troyani (karta va bank ma'lumotlarini o'g'irlaydi)|Банковский троян (крадёт данные карт и банка)|Banking trojan (steals card and bank data)
SMS o'g'irlovchi (SMS va tasdiqlash kodlarini ushlaydi)|Похититель SMS (перехватывает SMS и коды подтверждения)|SMS stealer (intercepts SMS and verification codes)
Josuslik dasturi (kontakt, rasm, yozishmalarni o'g'irlaydi)|Шпионская программа (крадёт контакты, фото, переписку)|Spyware (steals contacts, photos and chats)
Masofaviy boshqaruv - RAT (telefonni masofadan boshqaradi)|Удалённое управление — RAT (управляет телефоном на расстоянии)|Remote access - RAT (controls the phone remotely)
Fishing (soxta login yoki to'lov sahifasi)|Фишинг (поддельная страница входа или оплаты)|Phishing (fake login or payment page)
Soxta ilova (davlat, bank yoki mashhur ilova niqobida)|Поддельное приложение (под видом госуслуг, банка или известного приложения)|Fake app (poses as a government, bank or popular app)
Yuklovchi - dropper (boshqa zararli faylni o'rnatadi)|Загрузчик — dropper (устанавливает другой вредоносный файл)|Dropper (installs another malicious file)
To'lov talab qiluvchi - ransomware (qurilmani bloklaydi)|Вымогатель — ransomware (блокирует устройство)|Ransomware (locks the device)
Reklama dasturi - adware (majburiy reklama ko'rsatadi)|Рекламная программа — adware (навязывает рекламу)|Adware (forces advertisements)
Zararsiz (xavfli funksiya topilmadi)|Безвредный (опасных функций не найдено)|Harmless (no dangerous functions found)
Boshqa|Другое|Other
Yuborgan profil nomi|Имя профиля отправителя|Sender profile name
Yuborgan username|Username отправителя|Sender username
Yuborgan user ID|ID отправителя|Sender user ID
Guruh ID|ID группы|Group ID
APK havolasi|Ссылка на APK|APK link
Fayl nomi|Имя файла|File name
Fayl hajmi (bayt)|Размер файла (байт)|File size (bytes)
Oldin kelgan nusxa|Ранее поступившая копия|Earlier copy
Manba (MVD)|Источник (МВД)|Source (MVD)
Qaytarilgan marta|Количество возвратов|Times returned
Ko'rib chiqqan (Chilonzor)|Проверил (Чиланзар)|Reviewed by (Chilonzor)
Chilonzor izohi|Комментарий Чиланзара|Chilonzor note
Chilonzor bahosi (1-10 ball)|Оценка Чиланзара (1-10 баллов)|Chilonzor score (1-10)
Kelgan vaqt|Время поступления|Received at
APK ish|Работа APK|APK work
Botdan keldi|Поступило от бота|Received from the bot
Kursant oldi|Курсант взял|Claimed by analyst
Kursant qaytarib berdi|Курсант отказался|Released by analyst
Chilonzorga yuborildi|Отправлено в Чиланзар|Sent to Chilonzor
Chilonzor qaytardi|Чиланзар вернул|Returned by Chilonzor
Chilonzor qabul qildi|Чиланзар принял|Accepted by Chilonzor
Chilonzor xodimiga biriktirildi|Назначено сотруднику Чиланзара|Assigned to a Chilonzor employee
Topilmalar qo'shildi|Находки добавлены|
Topilma o'chirildi|Находка удалена|
Tahlil izohi yangilandi|Заметка анализа обновлена|
APK turi belgilandi|Тип APK указан|APK type set
Bo'sh APK deb belgilandi|Отмечено как пустой APK|Marked as an empty APK
Bo'sh APKdan tahlilga qaytarildi|Возвращено из пустых APK на анализ|Returned from empty APKs to analysis
Biriktirilgan Chilonzor xodimi|Назначенный сотрудник Чиланзара|Assigned Chilonzor employee
Tarix yozuvi|Запись истории|History record
Tarix|История|History
Bu topshiriqni boshqa kursant olgan yoki u boshlangan.|Задание уже взял другой курсант или оно начато.|
Bu topshiriq sizga biriktirilmagan yoki yuborib bo'lmaydi.|Задание не назначено вам или его нельзя отправить.|
OSINT kursant {student} topshiriqni ko'rib chiqish uchun yubordi: {title}.|Курсант OSINT {student} отправил задание на проверку: {title}.|
Bu topshiriqni boshqa operator olgan yoki u ko'rib chiqilmayapti.|Задание взял другой оператор или оно не на проверке.|
Tasdiqlashdan oldin ma'lumot foydali ekanini belgilang.|Перед подтверждением отметьте, что информация полезна.|
OSINT kursant profili topilmadi.|Профиль курсанта OSINT не найден.|
Bu topshiriqni tasdiqlash uchun sizga biriktirilmagan.|Это задание не назначено вам для подтверждения.|
{title} topshirig'ingiz tasdiqlandi. Sizga 10 ball berildi.|Ваше задание {title} подтверждено. Вам начислено 10 баллов.|
Qaytarish sababini yozing.|Укажите причину возврата.|
Bu topshiriq sizga biriktirilmagan.|Это задание не назначено вам.|
{title} topshirig'i tuzatish uchun qaytarildi.|Задание {title} возвращено на доработку.|
Port 1 dan 65535 gacha bo'lishi kerak.|Порт должен быть от 1 до 65535.|The port must be between 1 and 65535.
IP manzil noto'g'ri.|Неверный IP-адрес.|Invalid IP address.
Domen bo'sh.|Домен пуст.|The domain is empty.
Domen noto'g'ri.|Неверный домен.|Invalid domain.
Bu IP manzil, domen emas - IP bo'limiga kiriting.|Это IP-адрес, а не домен — введите его в раздел IP.|This is an IP address, not a domain - enter it under IP.
Telegram ID noto'g'ri: raqamli ID yoki @username kiriting.|Неверный Telegram ID: введите числовой ID или @username.|Invalid Telegram ID: enter a numeric ID or @username.
Noma'lum tur.|Неизвестный тип.|Unknown type.
Bu bo'lim uchun sizda ruxsat yo'q.|У вас нет доступа к этому разделу.|You do not have access to this section.
Faqat kursant yoki admin bu amalni bajara oladi.|Это действие доступно только курсанту или админу.|Only an analyst or admin can do this.
Faqat Chilonzor, Chilonzor Oper yoki admin bu amalni bajara oladi.|Это действие доступно только Чиланзару, Чиланзар Опер или админу.|
Baho yo'q|Нет оценки|No score
Juda past|Очень низко|Very low
Mening ishlarim|Мои работы|My works
Fayl, yuboruvchi, guruh, IP, domen yoki Telegram ID...|Файл, отправитель, группа, IP, домен или Telegram ID...|File, sender, group, IP, domain or Telegram ID...
Bu ish Chilonzor xodimi sifatida sizga biriktirilmagan.|Эта работа не назначена вам как сотруднику Чиланзара.|
Sizga jadvalda ustun ochilmagan - avval admin sizni kursant sifatida qo'shishi kerak.|Для вас нет столбца в таблице — сначала админ должен добавить вас курсантом.|You have no column in the table - the admin must add you as an analyst first.
Ish sizga biriktirildi - jadvalda sariq rangda.|Работа назначена вам — в таблице она жёлтая.|The work is assigned to you - shown in yellow in the table.
Ish qaytarib berildi - boshqa kursant olishi mumkin.|Вы отказались от работы — её может взять другой курсант.|The work was released - another analyst can claim it.
Chilonzorga yuborildi.|Отправлено в Чиланзар.|Sent to Chilonzor.
APK turi saqlandi.|Тип APK сохранён.|APK type saved.
Ish «Bo'sh APKlar» bo'limiga o'tkazildi.|Работа перенесена в раздел «Пустые APK».|The work was moved to Empty APKs.
Ish tahlilga qaytarildi.|Работа возвращена на анализ.|The work was returned to analysis.
Bu bosqichda ma'lumotni o'zgartirib bo'lmaydi.|На этом этапе данные изменить нельзя.|Data cannot be changed at this stage.
Bu ish sizga biriktirilmagan.|Эта работа не назначена вам.|This work is not assigned to you.
{count} ta qiymat qo'shildi.|Добавлено значений: {count}.|{count} value(s) added.
Barcha qiymatlar allaqachon kiritilgan.|Все значения уже внесены.|All values are already entered.
Qiymat o'chirildi.|Значение удалено.|Value deleted.
{count} ta qiymat oldingi ishdan ko'chirildi.|Скопировано значений из прежней работы: {count}.|{count} value(s) copied from the earlier work.
Ko'chiriladigan yangi qiymat yo'q.|Нет новых значений для копирования.|No new values to copy.
Izoh saqlandi.|Комментарий сохранён.|Note saved.
Reytingni ko'rishga ruxsatingiz yo'q.|У вас нет доступа к рейтингу.|You are not allowed to view the rating.
Qabul qilindi. Kursantga {score} ball berildi.|Принято. Курсанту начислено баллов: {score}.|Accepted. The analyst received {score} points.
Kursantga qaytarildi.|Возвращено курсанту.|Returned to the analyst.
Noto'g'ri amal.|Неверное действие.|Invalid action.
Faqat Chilonzor admin ishni xodimga biriktira oladi.|Назначать работы может только админ Чиланзара.|
Faol Chilonzor xodimini tanlang.|Выберите активного сотрудника Чиланзара.|
Ish Chilonzor xodimiga biriktirildi.|Работа назначена сотруднику Чиланзара.|
Fayl topilmadi.|Файл не найден.|File not found.
Ish va APK fayl o'chirildi.|Работа и файл APK удалены.|The work and APK file were deleted.
Chilonzor ko'rib chiqish bo'limiga ruxsatingiz yo'q.|У вас нет доступа к проверке Чиланзара.|
Fayl, yuboruvchi, IP, domen yoki Telegram ID...|Файл, отправитель, IP, домен или Telegram ID...|File, sender, IP, domain or Telegram ID...
O'rtachadan yuqori|Выше среднего|
O'rtachadan past|Ниже среднего|
O'rtacha|Средне|
Chilonzor jamoasini ko'rishga ruxsatingiz yo'q.|У вас нет доступа к команде Чиланзара.|
Faqat jamoa admini xodim qo'sha oladi.|Добавлять сотрудников может только админ команды.|
Xodim jamoaga qo'shildi.|Сотрудник добавлен в команду.|
Mavjud xodim jamoaga biriktirildi.|Существующий сотрудник закреплён за командой.|
Xodimlar tarixini ko'rishga ruxsatingiz yo'q.|У вас нет доступа к истории сотрудников.|
Bu foydalanuvchi Chilonzor xodimi emas.|Этот пользователь не сотрудник Чиланзара.|
Faqat o'z jamoangizdagi xodim tarixini ko'ra olasiz.|Вы можете видеть историю только своей команды.|
Faqat o'z ishlaringiz tarixini ko'ra olasiz.|Вы можете видеть только историю своих работ.|
Bu Akademiya bo'limini ko'rishga ruxsatingiz yo'q.|У вас нет доступа к этому разделу Академии.|
Akademiyaga topshiriq yuborish uchun ruxsatingiz yo'q.|Вам нельзя отправлять задания в Академию.|
Topshiriq Akademiyaga yuborildi.|Задание отправлено в Академию.|
Faqat OSINT kursant topshiriq olishi mumkin.|Брать задания может только курсант OSINT.|
Topshiriq sizga biriktirildi.|Задание назначено вам.|
Faqat OSINT kursant topshiriq yuborishi mumkin.|Отправлять задания может только курсант OSINT.|
Natijalar operatorlarga yuborildi.|Результаты отправлены операторам.|
Faqat Chilonzor Oper topshiriqni ko'rib chiqishi mumkin.|Проверять задания может только Чиланзар Опер.|
OSINT natijasi tasdiqlandi. Kursantga 10 ball berildi.|Результат OSINT подтверждён. Курсанту начислено 10 баллов.|
Topshiriq tuzatish uchun kursantga qaytarildi.|Задание возвращено курсанту на доработку.|
Kursant ismi, login yoki guruh...|Имя курсанта, логин или группа...|Analyst name, login or group...
Kursant jadvalga ustun sifatida qo'shildi.|Курсант добавлен столбцом в таблицу.|The analyst was added to the table.
Jadvalga kursant qo'shish|Добавить курсанта в таблицу|Add an analyst to the table
Kursant ma'lumoti yangilandi.|Данные курсанта обновлены.|Analyst details updated.
Kursantni tahrirlash|Изменить курсанта|Edit analyst
Kursant jadvaldan olib tashlandi.|Курсант убран из таблицы.|The analyst was removed from the table.
Kalit yoqildi.|Ключ включён.|Key enabled.
Kalit o'chirildi (faolsiz).|Ключ отключён.|Key disabled.
API kaliti o'chirildi.|Ключ API удалён.|API key deleted.
Tahlil izohi tozalandi.|Заметка анализа очищена.|
Bu ish allaqachon sizga biriktirilgan.|Эта работа уже назначена вам.|This work is already assigned to you.
Bu ishni boshqa kursant olgan: {officer}.|Эту работу взял другой курсант: {officer}.|Another analyst has claimed this work: {officer}.
Bu bosqichda ishni qaytarib bo'lmaydi.|На этом этапе отказаться от работы нельзя.|The work cannot be released at this stage.
APK turini ro'yxatdan tanlang.|Выберите тип APK из списка.|Select the APK type from the list.
Faqat tahlil qilinayotgan ishni bo'sh deb belgilash mumkin.|Отметить пустой можно только работу на анализе.|Only a work under analysis can be marked as empty.
Bu ish bo'sh APKlar ro'yxatida emas.|Этой работы нет в списке пустых APK.|This work is not in the empty APK list.
Bu ish hozir yuborib bo'lmaydigan holatda.|Сейчас эту работу нельзя отправить.|This work cannot be sent right now.
Yuborishdan oldin APK turini tanlang.|Перед отправкой выберите тип APK.|Select the APK type before sending.
Yuborishdan oldin kamida bitta IP, domen yoki Telegram ID kiriting.|Перед отправкой введите хотя бы один IP, домен или Telegram ID.|Enter at least one IP, domain or Telegram ID before sending.
#{id} {file} Chilonzor xodimiga biriktirishni kutmoqda.|#{id} {file} ожидает назначения сотруднику Чиланзара.|
Faqat faol Chilonzor xodimiga ish biriktirish mumkin.|Назначать работу можно только активному сотруднику Чиланзара.|
Faqat o'z jamoangizdagi xodimga ish biriktira olasiz.|Назначать работу можно только сотруднику своей команды.|
Faqat Chilonzorga yuborilgan ishni biriktirish mumkin.|Назначать можно только работу, отправленную в Чиланзар.|
Bu ish allaqachon ushbu xodimga biriktirilgan.|Эта работа уже назначена этому сотруднику.|
Boshqa jamoaga biriktirilgan ishni o'zgartira olmaysiz.|Нельзя изменить работу, назначенную другой команде.|
#{id} {file} sizga Chilonzor ko'rib chiqishi uchun biriktirildi.|#{id} {file} назначено вам для проверки Чиланзара.|
Qabul qilish uchun kursant ishiga 1 dan 10 gacha ball qo'ying.|Для принятия поставьте работе курсанта от 1 до 10 баллов.|To accept, score the analyst's work from 1 to 10.
Bu ish ko'rib chiqish holatida emas.|Эта работа не на проверке.|This work is not under review.
#{id} {file} bo'yicha tahlilingiz qabul qilindi. Sizga {score} ball berildi.|Ваш анализ #{id} {file} принят. Вам начислено баллов: {score}.|Your analysis of #{id} {file} was accepted. You received {score} points.
Qaytarish sababini (kamchiliklarni) yozish shart.|Обязательно укажите причину возврата (недостатки).|The reason for returning (shortcomings) is required.
#{id} {file} qaytarildi. Kamchiliklar: {note}|#{id} {file} возвращено. Недостатки: {note}|#{id} {file} was returned. Shortcomings: {note}
Audio xabar|Аудиосообщение|Audio message
Fayl|Файл|File
E'lonlar|Объявления|Announcements
Bildirishnomalar|Уведомления|Notifications
Administrator e'lonlari hammaga yuboriladi|Объявления администратора отправляются всем|Administrator announcements go to everyone
Ish jarayonidan avtomatik xabarlar|Автоматические сообщения о ходе работ|Automatic workflow messages
Juda tez yuboryapsiz. Bir oz kuting.|Вы отправляете слишком быстро. Подождите немного.|You are sending too fast. Please wait.
Suhbat topilmadi.|Чат не найден.|Chat not found.
Bu kanalga yozish mumkin emas.|В этот канал писать нельзя.|You cannot post to this channel.
Xabar matni yoki fayl kerak.|Нужен текст сообщения или файл.|A message or file is required.
Bu reaksiya mavjud emas.|Такой реакции нет.|This reaction does not exist.
Guruh, admin huquqi va kursant yozuvi rolga qarab avtomatik beriladi.|Группа, права админа и запись курсанта выдаются автоматически по роли.|Group, admin rights and analyst record are set automatically from the role.
Jamoa admini|Админ команды|Team admin
Faqat Chilonzor Oper / Hub xodimi uchun. Bo'sh qolsa, jamoaning birinchi admini olinadi.|Только для сотрудников Чиланзар Опер / Hub. Если пусто, берётся первый админ команды.|Only for Chilonzor Oper / Hub employees. If empty, the team's first admin is used.
Qo'shimcha guruhlar|Дополнительные группы|Additional groups
Chilonzor mas'ul admini|Ответственный админ Чиланзара|Responsible Chilonzor admin
Siz 1 daqiqada ruxsat etilgan so'rovlar limitidan (5 ta) oshib ketdingiz. Iltimos, bir oz kuting.|Вы превысили лимит запросов (5 в минуту). Подождите немного.|You exceeded the limit of 5 requests per minute. Please wait.
Rol berilmagan|Роль не назначена|No role assigned
Tizim rolini bildiradigan guruhni o'zgartirib yoki o'chirib bo'lmaydi.|Группу системной роли нельзя изменить или удалить.|
Barcha ishlar faqat ko'rish uchun. {hours} soatdan oshgani qizil.|Все работы только для просмотра. Дольше {hours} ч. — красным.|All works, view only. Over {hours} hours is shown in red.
Yaxshi|Хорошо|Good
A'lo|Отлично|Excellent
Past|Низко|Low
Chilonzor tezkor qidiruv bo'limi|Отдел уголовного розыска Чиланзара|
Chilonzor huquqbuzarliklar profilaktikasi bo'limi|Отдел профилактики правонарушений Чиланзара|
01-admin ikkala bo'limni ko'radi. 02-admin tezkor qidiruv, 03-admin huquqbuzarliklar profilaktikasi bo'limini boshqaradi.|Админ 01 видит оба отдела. Админ 02 управляет уголовным розыском, админ 03 — профилактикой правонарушений.|
— Rol berilmagan —|— Роль не назначена —|— No role assigned —
Admin — hamma narsa|Админ — полный доступ|Admin — full access
MVD — hammasini ko'radi (faqat o'qish)|МВД — видит всё (только чтение)|MVD — sees everything (read only)
Chilonzor admin 01 — barcha jamoalar|Админ Чиланзара 01 — все команды|Chilonzor admin 01 — all teams
Chilonzor admin 02 — Oper jamoasi|Админ Чиланзара 02 — команда Опер|Chilonzor admin 02 — Oper team
Chilonzor admin 03 — Hub jamoasi|Админ Чиланзара 03 — команда Hub|Chilonzor admin 03 — Hub team
Chilonzor Oper xodimi (admin 02 jamoasi)|Сотрудник Чиланзар Опер (команда админа 02)|Chilonzor Oper employee (admin 02 team)
Chilonzor Hub xodimi (admin 03 jamoasi)|Сотрудник Чиланзар Hub (команда админа 03)|Chilonzor Hub employee (admin 03 team)
Chilonzor xodimi (jamoasiz)|Сотрудник Чиланзара (без команды)|Chilonzor employee (no team)
"""


def _parse():
    for line in _ROWS.strip().splitlines():
        key, ru, en = line.split("|")
        yield key, {code: text for code, text in (("ru", ru), ("en", en)) if text}


FULL_TRANSLATIONS = dict(_parse())
