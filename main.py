def Print(man):
    for i in man:
        print(i, " - ", man[i])


def add(man, key, nom):
    if any(char.isdigit() for char in key):
        print("Помилка: Прізвище не може містити цифри")
        return


    if any(char.isalpha() for char in nom):
        print("Помилка: Номер не може містити букви")
        return

    for kluch, nomer in man.items():
        if nomer == nom:
            print("Номер", nom, "вже належить", kluch)
            return

    if key in man:
        print(f"Прізвище {key} вже існує в словнику:")
        print(f"{key} - {man[key]}")
        print("1 - Додати як нову людину (перезаписати)")
        print("2 - Скасувати додавання")
        try:
            choice = int(input("Оберіть дію: "))
            if choice == 1:
                man[key] = nom
                print(f"Додано {key}")
            else:
                print("Додавання скасовано")
        except:
            print("Некоректний ввід, додавання скасовано")
    else:
        man[key] = nom
        print("Добавлено", key)


def Del(man, key):
    if key in man:
        del man[key]
        print("Видалено", key)
    else:
        print("такого не знайдено")


def print_sort(man):
    man = {k: man[k] for k in sorted(man)}
    print("Відсортований словник: ")
    for i in man:
        print(i, " - ", man[i])


def find_priz(man, priz):
    if priz in man:
        print(priz, " - ", man[priz])
    else:
        print("у людини", priz, "немає номера або її не знайдено")


def find_nom(man, nom):
    found = False
    for key, value in man.items():
        if value == nom:
            print(key, " - ", value)
            found = True
    if not found:
        print("Немає інформації про людину з номером", nom)


nomery = {
    "Prikhodko": "+38033620350010",
    "Kropyvnytskyi": "+38011467044811",
    "Romanenko": "+38053094916898",
    "Derizemlya": "+3801323021338",
    "Zhuk": "+38023043222562",
    "Kuryanov": "+3800173846270",
    "Dubovets": "+38031726476940",
    "Stroganov": "+380724515698",
    "Nikolaenko": "+3801156096502",
    "Dron": "+380514527074"
}

while True:
    print("щоб вивести весь словник натисніть 1 ")
    print("щоб додати запис до словника натисніть 2 ")
    print("щоб видалити запис з словника натисніть 3 ")
    print("щоб вивести відсортований словник натисніть 4 ")
    print("щоб знайти людину за прізвищем у словнику натисніть 5 ")
    print("щоб знайти людину за телефоном у словнику натисніть 6 ")
    print("щоб вийти натисніть 0 ")

    try:
        ch = int(input("Оберіть дію: "))
    except:
        print("Некоректно введені дані")
        continue

    match ch:
        case 1:
            Print(nomery)
        case 2:
            key = input("введіть прізвище: ")
            nom = input("введіть номер: ")
            add(nomery, key, nom)
        case 3:
            key = input("введіть прізвище: ")
            Del(nomery, key)
        case 4:
            print_sort(nomery)
        case 5:
            key = input("введіть прізвище: ")
            find_priz(nomery, key)
        case 6:
            nom = input("введіть номер: ")
            find_nom(nomery, nom)
        case 0:
            break
        case _:
            print("команда не розпізнана")


