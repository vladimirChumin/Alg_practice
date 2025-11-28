from datetime import datetime


class LinkedList:
    def __init__(self):
        self.next = None   # указатель на следующий элемент

    def push_back(self, node):
        """Добавить элемент в конец списка."""
        cur = self
        while cur.next is not None:
            cur = cur.next
        cur.next = node

    def print_list(self):
        """Печать всех элементов списка (пропуская служебную голову)."""
        cur = self.next
        while cur:
            print(cur)
            cur = cur.next

    def bubble_sort(self, key):
        """Простая пузырьковая сортировка по заданному ключу."""
        if not self.next:
            return

        changed = True
        while changed:
            changed = False
            cur = self.next
            while cur and cur.next:
                if key(cur) > key(cur.next):
                    cur.swap(cur.next)
                    changed = True
                cur = cur.next


class Car(LinkedList):
    def __init__(self, owner="", brand="", fuel_type="", engine_power=0,
                 tank_volume=0, fuel_left=0, oil_volume=0, tech_date="01.01.1900"):
        super().__init__()  # создаём поле next

        self.owner = owner
        self.brand = brand
        self.fuel_type = fuel_type
        self.engine_power = engine_power
        self.tank_volume = tank_volume
        self.fuel_left = fuel_left
        self.oil_volume = oil_volume
        self.tech_date = datetime.strptime(tech_date, "%d.%m.%Y")

    def __str__(self):
        return (f"{self.owner}, {self.brand}, {self.engine_power} HP, "
                f"ТО {self.tech_date.strftime('%d.%m.%Y')}")

    def swap(self, other: "Car"):
        """Обмен полями двух автомобилей (для сортировки)."""
        self.owner, other.owner = other.owner, self.owner
        self.brand, other.brand = other.brand, self.brand
        self.fuel_type, other.fuel_type = other.fuel_type, self.fuel_type
        self.engine_power, other.engine_power = other.engine_power, self.engine_power
        self.tank_volume, other.tank_volume = other.tank_volume, self.tank_volume
        self.fuel_left, other.fuel_left = other.fuel_left, self.fuel_left
        self.oil_volume, other.oil_volume = other.oil_volume, self.oil_volume
        self.tech_date, other.tech_date = other.tech_date, self.tech_date

    # --------- специальные сортировки ---------

    def sort_by_brand(self):
        self.bubble_sort(key=lambda car: car.brand.lower())

    def sort_by_engine_power(self):
        self.bubble_sort(key=lambda car: car.engine_power)

    def sort_by_tech_date(self):
        self.bubble_sort(key=lambda car: car.tech_date)

    # --------- поиск ---------

    def find_by_brand(self, brand: str):
        """Найти все машины с данной маркой."""
        res = []
        cur = self.next
        while cur:
            if cur.brand.lower() == brand.lower():
                res.append(cur)
            cur = cur.next
        return res

    def find_by_engine_power(self, power: int):
        """Найти все машины с данной мощностью двигателя."""
        res = []
        cur = self.next
        while cur:
            if cur.engine_power == power:
                res.append(cur)
            cur = cur.next
        return res



def main():
    # служебная голова списка (пустой Car)
    cars = Car()

    # 10 узлов Car
    cars_data = [
        ("Иванов",   "Toyota",  "95", 150, 55, 20, 1.5, "21.05.2023"),
        ("Петров",   "BMW",     "98", 240, 60, 10, 2.0, "11.03.2024"),
        ("Сидоров",  "Audi",    "95", 180, 58, 30, 1.2, "05.09.2022"),
        ("Кузнецов", "Lada",    "92", 100, 43, 15, 1.0, "10.01.2023"),
        ("Смирнов",  "Kia",     "95", 130, 50, 25, 1.3, "30.06.2024"),
        ("Попов",    "Hyundai", "95", 140, 52, 18, 1.4, "18.02.2023"),
        ("Соколов",  "Mazda",   "95", 160, 56, 22, 1.5, "09.09.2022"),
        ("Лебедев",  "Ford",    "92", 120, 48, 12, 1.1, "14.04.2023"),
        ("Козлов",   "Nissan",  "95", 170, 57, 28, 1.6, "01.12.2023"),
        ("Новиков",  "Skoda",   "95", 150, 55, 19, 1.4, "25.07.2024"),
    ]

    # добавление 10 машин (push_back)
    for data in cars_data:
        car = Car(*data)
        cars.push_back(car)

    print("Исходный список (10 машин):")
    cars.print_list()
    print("-" * 40)

    # ---------- Сортировка по марке ----------
    print("Сортировка по марке автомобиля:")
    cars.sort_by_brand()
    cars.print_list()
    print("-" * 40)

    # ---------- Сортировка по мощности ----------
    print("Сортировка по мощности двигателя:")
    cars.sort_by_engine_power()
    cars.print_list()
    print("-" * 40)

    # ---------- Добавление новой машины ----------
    print("Добавление новой машины:")
    new_car = Car("Фёдоров", "BMW", "98", 240, 60, 5, 2.1, "10.10.2025")
    cars.push_back(new_car)
    cars.print_list()
    print("-" * 40)

    # ---------- Поиск по марке ----------
    print("Поиск всех BMW:")
    found_bmw = cars.find_by_brand("BMW")
    for car in found_bmw:
        print(car)
    print("-" * 40)

    # ---------- Поиск по мощности ----------
    print("Поиск всех машин с мощностью 150 HP:")
    found_150 = cars.find_by_engine_power(150)
    for car in found_150:
        print(car)
    print("-" * 40)


if __name__ == "__main__":
    main()
