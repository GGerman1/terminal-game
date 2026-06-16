
print("игра начинается.")
print("город хоукинс.")
print("поздний вечер")
print("тишина.")

name = ""
while name == "":
    name = input("ввди имя персонажа: ")

print("тебя зовут " + name + ".")
print("ты сидишь в своей комнате.")
print("рядом лежит рация.")

print("1 - включить рацию")
print("2 - не трогать рацию")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты не включаешь рацtю.")
    print("ночь проходит странно.")
    print("утром дом пуст.")
    print("демогоргон был здесь.")
    print("ты пронрал")
    exit()

print("ты включаешь рацию.")
print("слишен тебе шум и помехи.")

print("1 - ответить")
print("2 - выключить")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ти выключаешь рацию.")
    print("шаги у двери.")
    print("демогоргон входит.")
    print("ты проиграл.")
    exit()

print("ты отвечаешь по рации.")
print("голос говорит твое имя.")

print("1 - выйти из дома")
print("2 - спрятаться в доме")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты пряешься.")
    print("дверь ломается")
    print("демогоргон зназодит тебя.")
    print("ты проиграл.")
    exit()

print("ты выходишь на улицу.")
print("улица пустая")
print("фонари не работают.")

print("ты идешь по дороге.")
print("перед тобой лес.")

items = ["фонарик", "рация", "нож"]
inventory = []

print("на земле лижат предметы:")
for item in items:
    print("- " + item)

item_choice = ""
while item_choice not in items:
    item_choice = input("выбери предмет: ").lower()

inventory.append(item_choice)
print("ты берешь " + item_choice + ".")

print("ты слышишь звук из леса.")

print("1 - зайти в лес")
print("2 - остаться на дороге")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты остаешься на дороге.")
    print("из темноты выходит демогоргон.")
    print("ты проиграл.")
    exit()

print("ты заходишь в лес.")
print("деревья скрипят.")

print("ты видишь старую тропу.")

print("1 - идти по тропінке")
print("2 - свернуть в сторону")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты сворачиваешь.")
    print("земля проваливается.")
    print("демогоргон рядом.")
    print("ты проиграл.")
    exit()

print("ты идешь по тропе.")
print("впереди здание.")

print("это лаборатория.")
print("окна разбиты.")

print("1 - войти")
print("2 - обойти")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты обходишь здание.")
    print("что-то хватает тебя.")
    print("демогоргон атакует.")
    print("ты проиграл.")
    exit()

print("ты входишь в лабораторию.")
print("внутри темно.")

print("ты видишь коридор.")
print("1 - идти вперед")
print("2 - вернуться назад")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты поворачиваешь назад.")
    print("дверь закрыта.")
    print("демогоргон здесь.")
    print("ты проиграл.")
    exit()

print("ты идешь вперед.")
print("лампы мигают.")

print("ты слышишь дыхание.")

print("1 - спрятаться")
print("2 - бежать")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты бежишь.")
    print("падаешь.")
    print("демогоргон догоняет.")
    print("ты проиграл.")
    exit()

print("ты прячешься.")
print("шаги проходят мимо.")

print("ты находишь лестницу.")
print("1 - спуститься")
print("2 - остаться")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты остаешься.")
    print("стена ломается.")
    print("демогоргон нападает.")
    print("ты проиграл.")
    exit()

print("ты спускаешься вниз.")
print("воздух тяжелый.")

print("ты видишь дверь.")
print("1 - открытие дверь")
print("2 - уйти")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "2":
    print("ты уходишь.")
    print("портал открывается.")
    print("демогоргон выходит.")
    print("ты проиграл")
    exit()

print("ты открываешь дверь.")
print("за дверью портал.")

print("1 - закрыть портал")
print("2 - войти в портал")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "1":
    if "рация" in inventory:
        print("ты используешь рцию.")
        print("сигнал усиливается.")
        print("портал закрываетс")
        print("тишина.")
        print("ты выжил.")
    else:
        print("у тебя нет рации.")
        print("портал открыт.")
        print("демогоргон выходит.")
        print("ты проиграл.")
    exit()

print("ты входишь в портал.")
print("это изнанка.")

print("все вокруг темное.")
print("ты слышиш крик.")

print("1 - бежать")
print("2 - сражаться")

choice = ""
while choice not in ["1", "2"]:
    choice = input(">>> ")

if choice == "1":
    print("ты бежишь.")
    print("дороги нет.")
    print("демогоргон ловит тебя.")
    print("ты проиграл.")
    exit()

if "нож" in inventory:
    print("ты используешь нож.")
    print("демогоргон отступает.")
    print("ты находишь выход.")
    print("ты выжил.")
else:
    print("у тебя нет оружия.")
    print("демогоргон побеждает.")
    print("ты проиграл.")
    