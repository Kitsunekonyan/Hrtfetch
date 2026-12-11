# Скрипт просчёта времени ЗГТ и вывод основной информации о медицинских препаратах
# принимаемых для гормональной заместительной терапии
# Алиса Лисицких 2023-2026
import datetime

# Читает файл genparam.txt (сам определяет, UTF-8 это или стандартная кодировка Windows)
try:
    with open("genparam.txt", "r", encoding="utf-8-sig") as f:
        fopen = f.readlines()
except UnicodeDecodeError:
    with open("genparam.txt", "r", encoding="cp1251") as f:
        fopen = f.readlines()

# Читает вторую строку в текстовом файле и подставляет имя
name = fopen[1].strip()
# Читает четвертую строку и подставляет дату начала згт
hrtstart = datetime.datetime.strptime(fopen[3].strip(), "%Y, %m, %d, %H, %M")
# Читает шестую строку и подставляет название препарата для згт
antiandrogen = fopen[5].strip()
# Читает восьмую строку и подставляет дозировку препарата
doze = fopen[7].strip()
# Читает 10 строку и подставляет сколько раз принимать в день
perday = fopen[9].strip()

# Сам определяет "раз" или "раза" в зависимости от числа
match int(perday) % 10:
    case 2 | 3 | 4 if int(perday) % 100 not in (12, 13, 14): endperday = "раза"
    case _: endperday = "раз"

# Читает 12 строку и подставляет дату рождения
bday = datetime.datetime.strptime(fopen[11].strip(), "%Y, %m, %d")

# Получает текущую дату
today_date = datetime.datetime.now()

# Отнимает от сегодняшней даты дату начала згт
date_dif = today_date - hrtstart
# Убирает всё, оставляя только количество дней
daystotal = date_dif.days

lifetime = today_date - bday
# Считает полные года
years = today_date.year - bday.year - ((today_date.month, today_date.day) < (bday.month, bday.day))

match years % 10:
    case 1 if years % 100 != 11: yearsname = "год"
    case 2 | 3 | 4 if years % 100 not in (12, 13, 14): yearsname = "года"
    case _: yearsname = "лет"

# [ Начало вывода на экран
print("{0}, с начала вашей згт прошло {1} дней".format(name, daystotal))
print(f"Вы начали принимать гормоны с {hrtstart}")
print("Ваш возраст {0} {1}. Вы прожили уже {2} дней".format(years, yearsname, lifetime.days))
print("")

print("Вы принимаете:")
print("1. {0} в дозировке {1} {2} {3} в день ".format(antiandrogen, doze, perday, endperday))
print("")

# Конец вывода на экран ]
# Забавно, но винда удаляла исполняемый файл, когда я делала по другому, воспринимая
# мою программу за троян. Пришлось такой костыль оставить.
input("Нажмите любую клавишу чтобы выйти...")
