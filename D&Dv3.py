from colorama import Fore, Back, Style

class Character:
    def __init__(self, name, dialogue):
        self.name = name
        self.dialogue = dialogue

class Quest:
    def __init__(self):
        self.characters = []
        self.inventory = Inventory()
        self.points = 0

    def add_character(self, character):
        self.characters.append(character)
        print(f"You met {character.name}!")
        self.award_points(5)

    def interact_with_character(self, character_name):
        for character in self.characters:
            if character.name == character_name:
                print(f"{character.name}: {character.dialogue}")
                self.award_points(7)
                return
        print("You don't know anyone by that name.")

    def enter_quest(self, character_name):
        print("Он просит чтобы вы расправились с ним!")
        print("Вы можете:")
        print(Fore.GREEN + "1. Спать")
        print("2. Пойти в лес за оборотнем")
        choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
        if choice == "1":
            print(Fore.LIGHTBLUE_EX + "Вас убили во сне")
            return end_game()
        elif choice == "2":
            return forest_path()
        else:
            print("Некорректный ввод. Пожалуйста, введите 1/2.")
            return talk_to_people()


    def point (self):
        self.award_points(10)
    def display_characters(self):
        print("Characters you've met:")
        for character in self.characters:
            print(f"- {character.name}")

    def award_points(self, points):
        self.points += points
        print(f"You earned {points} points!")

    def display_points(self):
        print(f"You have {self.points} points.")
class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)
        print(f"Вы взяли {item} к себе в сумку.")

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"Вы выкинули {item} из вашей сумки.")
        else:
            print("У вас нет такого предмета.")

    def display_inventory(self):
        print("Ваша сумка:")
        for item in self.items:
            print(f"- {item}")

# Create a quest
quest0 = Quest()

# Add some characters to the quest
quest0.add_character(Character("Gandalf", "Вам нужно выполнить квест."))
quest0.add_character(Character("Legolas", "Я наблюдал за вами издалека. У вас есть потенциал."))
quest0.point()
# Display the characters
quest0.display_characters()

# Interact with a character
quest0.interact_with_character("Gandalf")

# Add some items to the inventory
quest0.inventory.add_item("sword")
quest0.inventory.add_item("shield")
quest0.inventory.add_item("potion")

# Display the inventory
quest0.inventory.display_inventory()

# Display the points
quest0.display_points()


quest=Quest()

quest.add_character(Character("Крестьянин", "Он просит чтобы вы расправились с ним!"))
def start_adventure():
    print("Добро пожаловать в текстовый квест!")
    print("Вы стоите на перекрестке. Куда вы пойдете?")
    print(Fore.GREEN + "1. Налево")
    print("2. Направо")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return forest_path()
    elif choice == "2":
        return mountain_path()
    else:
        print("Неправильный ввод. Попробуйте снова.")
        return start_adventure()

def forest_path():
    print("Вы идете по лесной тропе.")
    print("Вы слышите шум в кустах. Что вы сделаете?")
    print(Fore.GREEN + "1. Пойдёте к шуму")
    print("2. Уйдёте от шума")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return meet_monster()
    elif choice == "2":
        return find_clearing()
    else:
        print("Неправильный ввод. Попробуйте снова.")
        return forest_path()

def mountain_path():
    print("Вы идете по горной тропе.")
    print("Вы видите пещеру. Что вы сделаете?")
    print(Fore.GREEN + "1. Войти в пещеру")
    print("2. Взойти на гору")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return find_treasure()
    elif choice == "2":
        return climb_mountain()
    else:
        print("Неправильный ввод. Попробуйте снова.")
        return mountain_path()

def meet_monster():
    print("Вы встречаете монстра!")
    print("Вы можете:")
    print(Fore.GREEN + "1. Сразиться с монстром")
    print("2. Пытаться убежать")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return fight_monster()
    elif choice == "2":
        return run_away()
    else:
        print("Неправильный ввод. Попробуйте снова.")
        return meet_monster()


def find_clearing():
    print("Вы находитесь в чистом поле.")
    print("Вы видите свет вдали.")
    print("Вы можете:")
    print(Fore.GREEN + "1. Идти к свету")
    print("2. Направиться в горы")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return find_village()
    elif choice == "2":
        return mountain_path()
    else:
        print("Неправильный ввод. Попробуйте снова.")
        return find_clearing()


def find_treasure():
    print("Вы находитесь в пещере.")
    print("Вы видите сундук с сокровищами!")
    print("Вы можете:")
    print(Fore.GREEN + "1. Открыть сундук")
    print("2. Уйти из пещеры в лес")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return open_chest()
    elif choice == "2":
        return forest_path()
    else:
        print("Неправильный ввод. Попробуйте снова.")
        return find_treasure()
def end_game():

    print(Fore.LIGHTRED_EX, Back.BLACK + "YOU DIED")


def climb_mountain():
    print("Вы поднимаетесь на вершину горы.")
    print("Вы видите вид с вершины!")
    print("Виднеется деревня!")
    print("Вы можете:")
    print(Fore.GREEN + "1. Спуститься в пещеру")
    print("2. Отправиться в деревню")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return find_treasure()
    elif choice == "2":
        return find_village()
    else:
        print("Неправильный ввод. Попробуйте снова.")
        return climb_mountain()
def chel():
    print(Fore.RESET + "Крестьянин отдаёт вам карту до города")
    print("Он вас благодарит и желает удачи в путешествии")
    print(Fore.YELLOW + "ВЫ ПРОШЛИ ИГРУ!")
def fight_monster():
    print("Вы сражаетесь с монстром!")
    print(Fore.LIGHTYELLOW_EX + "Вы победили!")
    print(Fore.RESET + "Вы слышите голос крестьянина")
    print("Он завёт вас")
    return chel()


def run_away():
    print(Fore.RED + "Вы не убежали от монстра!")
    return end_game()

def talk_to_people():
    quest = Quest()
    print("Вы узнаёте от крестьянина о оборотне.")
    quest.add_character(Character("Крестьянин", "Он просит чтобы вы расправились с ним!"))
    print("Вы можете:")
    print(Fore.GREEN + "1. Спать")
    print("2. Пойти в лес за оборотнем")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        print(Fore.LIGHTBLUE_EX +"Вас убили во сне")
        return end_game()
    elif choice == "2":
        return forest_path()
    else:
        print("Некорректный ввод. Пожалуйста, введите 1/2.")
        return talk_to_people()
def find_village():
    print("Вы находитесь в деревне.")
    print("Вы видите людей!")
    print("Вы можете:")
    print(Fore.GREEN + "1. Поговорить с людьми")
    print("2. Пойти в таверну")
    choice = input(Fore.RESET + "Введите номер вашего выбора: ").strip()
    if choice == "1":
        return talk_to_people()
    elif choice == "2":
        return chil()
    else:
        print("Некорректный ввод. Пожалуйста, введите 1/2.")
        return find_village()
def open_chest():
    return end_game()

def chil():
    print("Вы пришли в таверну")
    print("Увидели знакомое лицо")
    print("Им оказался Кейл")
    print("Вы решили подойти и поговорить с ним")
    print("От него вы узнаёте,о смерти Баклера")
    print("Вас поглощает ненависть и вы хотите отомстить!")
    print("Вы просите помощь у Кейла")
    print("С улыбкой он соглашается")
    print("Но с чего вы начнёте?")
    print(Fore.GREEN + "1. ?")
    print("2. ")

a = input("Нажмите пробел или 2 для старта")
if a == ' ':
    start_adventure()
elif a == '2':
    end_game()
else:
    print(Fore.LIGHTRED_EX + "BAN")