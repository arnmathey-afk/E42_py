class Plant:
    growth_total: float = 0

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        if float(height) < 0:
            self._height = 0.0
        else:
            self._height = float(height)
        if int(days) < 0:
            self._age = 0
        else:
            self._age = int(days)
        print(f"=== {self.__class__.__name__}")
        self.show()

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self, s_growth: float) -> None:
        growth = float(s_growth)
        self.age(int(growth / 2.1))
        self._height += growth
        Plant.growth_total += growth

    def age(self, days: int) -> None:
        self._age += int(days)

    def set_age(self, days: int) -> None:
        if int(days) < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = int(days)
            print(f"Age updated: {days} days")

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if float(height) < 0:
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected\n")
        else:
            self._height = float(height)
            print(f"Height updated: {height}cm")

    def get_height(self) -> float:
        return self._height


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 days: int, color: str) -> None:
        self.color = color
        self.blooming = 0
        super().__init__(name, height, days)

    def bloom(self) -> None:
        self.blooming = 1
        print(f"[asking the {self.name} to bloom]")

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.blooming == 1:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 days: int, trunk_diameter: float) -> None:
        self.trunk_diameter = trunk_diameter
        self.shade = 0
        super().__init__(name, height, days)

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter : {self.trunk_diameter:.1f}cm")

    def produce_shade(self, shade: int) -> None:
        self.shade = shade
        print(f"[asking the {self.name} to produce shade]")
        if self.shade == 1:
            print(f"Tree {self.name} has a shade of :", end=" ")
            print(f"{self._height:.1f}cm long", end=" ")
            print(f"{self.trunk_diameter:.1f}cm wide.")
        else:
            print(f"Tree {self.name} produces not a shade!")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, days: int,
                 harvest_season: str) -> None:
        self.harvest_season = harvest_season
        self.kcal = 0
        super().__init__(name, height, days)

    def show(self) -> None:
        super().show()
        print(f" harvest: {self.harvest_season}")
        print(f" Nutritionnal value: {self.kcal}")

    def age(self, days: int) -> None:
        super().age(days)
        self.kcal += days

    def grow(self, growth: float) -> None:
        super().grow(growth)
        days = int(float(growth) / 2.1)
        self.kcal += days
        print(f"[make {self.name} grow and age for {days} days]")


def ft_plant_types() -> None:
    print("=== Garden plant types ===")
    rose = Flower("Rose", 15, 10, "red")
    rose.bloom()
    rose.show()
    tree = Tree("oaks", 200, 365, 5)
    tree.produce_shade(1)
    print("")
    vegie = Vegetable("Tomato", 5, 10, "April")
    vegie.grow(20)
    vegie.show()
    vegie.age(10)
    vegie.show()


if __name__ == "__main__":
    ft_plant_types()
