class Character:
    def __init__(self, name, age):
        self.name = name
        self.age = age

rick = Character("Рик", 70)
morty = Character("Морти", 14)
print(rick.name)
print(morty.name)
rick.name = "Рик Рик"
print(rick.name)
print(morty.name)

class User:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
    def greet(self):
        return(f"Добро пожаловать, {self.name} {self.surname}!")
user = User("Ivan", "Ivanov")
print(user.greet())
class LoginPage:
    def __init__(self):
        # Защищённые атрибуты -- локаторы (в реальности здесь будут объекты playwright, 
        # но сейчас мы только демонстрируем принцип)
        self._username_field = "#username"
        self._password_field = "#password"
        self._login_button = "button[type='submit']"

    # Публичные методы -- интерфейс страницы
    def login(self, username, password):
        """Выполняет вход в систему."""
        # Внутри метода мы работаем с защищёнными атрибутами
        self._type_text(self._username_field, username)
        self._type_text(self._password_field, password)
        self._click(self._login_button)

    # Защищённые вспомогательные методы
    def _type_text(self, locator, text):
        print(f"Ввод текста в элемент {locator}: '{text}'")

    def _click(self, locator):
        print(f"Клик по элементу: {locator}")


class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    
    def deposit(self, amount):
        if amount > 0:
            self._balance = self._balance + amount
        else:
            raise ValueError("Ошибка")

    def withdraw(self, amount):
        if 0 <= amount <= self._balance:
            self._balance = self._balance - amount
        else:
            raise ValueError("Ошибка")
    def get_balance(self):
        return self._balance


animals = [
    Dog("Шарик"),
    Cat("Кузя"),
    Dog("Рекс")
]
 
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "Какое-то животное издаёт звук"
class Dog(Animal):
    def speak(self):
        return f"Гав-гав! Меня зовут {self.name}"
class Cat(Animal):
    def speak(self):
        return f"Мяу! Я {self.name}"
def describe_animal(animal):
    print(f"Это животное говорит: {animal.speak()}")
    for animal in animals:
        describe_animal(animal)
    


class Vehicle:
    def __init__(self, brand, model, year):
        self._brand = brand
        self._model = model
        self._year = year
    def info(self):
        return f"Транспортное средство: {self._brand} {self._model}, {self._year} год" 
    def move(self):
        return "Транспортное средство движется"
class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
    def info(self):
            return f"Автомобиль: {self._brand} {self._model}, {self._year} год, топливо: {self.fuel_type}"
    def move(self):
            return "Автомобиль едет по дороге"
class Boat(Vehicle):
    def __init__(self, brand, model, year, length):
        super().__init__(brand, model, year)
        self.length = length
    def info(self):
        return f"Лодка: {self._brand} {self._model}, {self._year} год, длина: {self.length} м"
    def move(self):
        return "Лодка плывёт по воде"
class Bicycle(Vehicle):
    def __init__(self, brand, model, year, gears):
        super().__init__(brand, model, year)
        self.gears = gears
    def info(self):
        return f"Велосипед: {self._brand} {self._model}, {self._year} год, скоростей: {self.gears}"
    def move(self):
        return "Велосипед едет, крутя педали"
    
vehicles = [
    Car("Toyota", "Camry", 2020, "бензин"),
    Boat("Yamaha", "242X", 2022, 7.3),
    Bicycle("Giant", "Talon", 2021, 21),
    Car("Tesla", "Model 3", 2023, "электричество")
]

def describe_vehicle(vehicle):
    print(vehicle.info())
    print(vehicle.move())


class Book:
    def __init__(self, title, author, year, is_available = True):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = is_available
    def borrow(self):
        if self.is_available == True:
            self.is_available = False
            return f"Книга {self.title} выдана читателю"
        else:
            raise ValueError(f"Книга {self.title} уже выдана")
    def return_book(self):
        if self.is_available == False:
            self.is_available = True
            return f"Книга {self.title} возвращена в библиотеку"
        else:
            raise ValueError(f"Книга {self.title} уже в библиотеке")
    def get_info(self):
        status = "Доступна" if self.is_available else "Выдана"
        return f"'{self.title}' - {self.author} ({self.year} год) - {status}"
books = [
    Book("Мастер и Маргарита", "Булгаков", 1967),
    Book("Преступление и наказание", "Достоевский", 1866),
    Book("Война и мир", "Толстой", 1869),
    Book("Евгений Онегин", "Пушкин", 1833)
]
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    @property
    def celsius(self):
        return self._celsius

    @property
    def fahrenheit(self):
        return  self._celsius * 9 / 5 + 32

temp = Temperature(25)
print(temp.celsius)      # 25
print(temp.fahrenheit)