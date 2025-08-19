class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
    def display_info(self):
        print(self.username , self.email)

class Admin(User):
    def ban_user(self, user):
        print(f"Пользователь: {user.username} заблокирован!")

class Guest(User):
    visit_count = 0
    def increment_visits(self):
        self.visit_count += 1
        print(f"{self.username} посетил сайт {self.visit_count}")

# Создаем объекты
admin = Admin("Admin1", "admin@example.com")
guest1 = Guest("Guest1", "guest1@example.com")
guest2 = Guest("Guest2", "guest2@example.com")

# Вывод информации
admin.display_info()
guest1.display_info()
guest2.display_info()

# Гости посещают сайт
guest1.increment_visits()
guest1.increment_visits()
guest2.increment_visits()

# Админ блокирует одного из пользователей
admin.ban_user(guest1)