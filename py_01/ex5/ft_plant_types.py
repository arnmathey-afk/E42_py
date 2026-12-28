class Plant:
    growth_total: float = 0

    def __init__(self, name: str, height: float, days: int):
        self.name = name
        self._height = float(height)
        self._days = int(days)
        print(f"=== {self.__class__.__name__}")
        self.show()

    def show(self) -> str:
        return (f"{self.name}: {self._height:.1f}cm, {self._days} days old")

    def grow(self, growth: float):
        self._height += float(growth)
        Plant.growth_total += float(growth)

    def age(self, days: int):
        self._days += days

    def set_age(self, days: int):
        if days < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days
            print(f"Age updated: {days} days")

    def set_height(self, height: float):
        if height < 0:
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected\n")
        else:
            self._height = height
            print(f"Height updated: {height}cm")


class Flower(Plant):
    def __init__(self, name: str, height: float, days: int, color: str):
        self.color = color
        self.blooming = 0
        super().__init__(name, height, days)

    def bloom(self):
        self.blooming = 1
        print(f"[asking the {self.name} to bloom]")

    def show(self):
        print(super().show())
        print(f" Color: {self.color}")
        if self.blooming == 1:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 days: int, trunk_diameter: str):
        self.trunk_diameter = trunk_diameter
        self.shade = 0
        super().__init__(name, height, days)

    def show(self):
        print(super().show())
        print(f"Trunk diameter : {self.trunk_diameter:.1f}cm")

    def produce_shade(self, shade: int):
        self.shade = int(shade)
        print(f"[asking the {self.name} to produce shade]")
        if self.shade == 1:
            print(f"Tree {self.name} has a shade of :", end=" ")
            print(f"{self._height:.1f}cm long", end=" ")
            print(f"{self.trunk_diameter:.1f}cm wide.")
        else:
            print(f"Tree {self.name} produces not a shade!")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, days: int,
                 harvest_season: str, kcal: str):
        self.harvest_season = harvest_season
        self.kcal = int(kcal)
        super().__init__(name, height, days)

    def show(self):
        print(super().show())
        print(f" harvest_seasonest harvest_season: {self.harvest_season}")
        print(f" Nutritionnal value: {self.kcal}")

    def grow(self, growth: float):
        days = int(float(growth) * 2.1)
        self.kcal += days
        self._days += days
        self._height += 2.1 * days
        print(f"[make {self.name} grow and age for {days} days]")
        self.show()


def ft_plant_types():
    print("=== Garden plant types ===")
    rose = Flower("Rose", 15, 10, "red")
    rose.bloom()
    rose.show()
    print()
    tree = Tree("oaks", 200, 365, 5)
    tree.produce_shade(1)
    print()
    vegie = Vegetable("Tomato", 5, 10, "April", 0)
    vegie.grow(20)


if __name__ == "__main__":
    ft_plant_types()
