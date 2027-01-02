class Plant:
    growth_total: float = 0

    @staticmethod
    def check_year_old(days: int) -> bool:
        if days > 365:
            print(f"Is {days} more than a year= -> True")
            return True
        else:
            print(f"Is {days} more than a year= -> False")
            return False

    @classmethod
    def anonymous(cls, name: str) -> "Plant":
        return cls(name, 0, 0)

    def __init__(self, name: str, height: float, days: int) -> None:
        self._stats = self.Stats(name)
        self.name = name
        self._height = 0.0
        self.set_height(height)
        self._age = 0
        self.set_age(days)
        self.show()

    def show(self) -> None:
        self._stats._show_c += 1
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self, s_growth: float) -> None:
        growth: float = s_growth
        self.age(round(growth))
        self._stats._grow_c += 1
        self._height += growth
        self.growth_total += growth

    def age(self, s_days: int) -> None:
        days: int = s_days
        self._stats._age_c += 1
        self._age += days
        print(f"Age updated: {days} days")

    def set_age(self, days: int) -> bool:
        if days < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
            return False
        else:
            self._age = days
            return True

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected\n")
            return False
        else:
            self._height = height
            return True

    def get_height(self) -> float:
        return self._height

    def data(self) -> None:
        self._stats.data()

    class Stats:
        def __init__(self, name: str):
            self.name_stat = name
            self._grow_c = 0
            self._age_c = 0
            self._show_c = 0

        def data(self) -> None:
            print(f"[Statistics for {self.name_stat}]")
            print("Stats:", end=" ")
            print(f"{self._grow_c} grow, {self._age_c} age, {self._show_c} show")


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 days: int, color: str) -> None:
        self.color = color
        self.blooming = 0
        super().__init__(name, height, days)

    def bloom(self, height: float) -> None:
        super().grow(height)
        self.blooming += 1
        print(f"[asking the {self.name} to grow and bloom]")

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.blooming == 1:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 days: int, trunk_diameter: int) -> None:
        self.trunk_diameter = trunk_diameter
        self.shade = 0
        super().__init__(name, height, days)

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter : {self.trunk_diameter:.1f}cm")

    def data(self) -> None:
        super().data()
        print(f" shade {self.shade}")

    def produce_shade(self) -> None:
        self.shade += 1
        print(f"[asking the {self.name} to produce shade]")
        print(f"Tree {self.name} has a shade of :", end=" ")
        print(f"{self._height:.1f}cm long", end=" ")
        print(f"{self.trunk_diameter:.1f}cm wide.")


class Seed(Flower, Plant):
    def __init__(self, name: str, height: float, days: int,
                 color: str, seeds: int) -> None:
        self.seeds = seeds
        super().__init__(name, height, days, color)

    def bloom(self, height: float) -> None:
        super().grow(height)
        day: int = round(height * 2.1)
        super().age(day)
        self.blooming += 1
        print(f"[asking the {self.name} to grow and bloom and age]")
        self.seeds += 42 * self.blooming

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


class Vegetable(Plant):

    def __init__(self, name: str, height: float, days: int,
                 harvest_season: str) -> None:
        self.harvest_season = harvest_season
        self.kcal = 0
        super().__init__(name, height, days)

    def show(self) -> None:
        super().show()
        print(f" harvest : {self.harvest_season}")
        print(f" Nutritionnal value: {self.kcal}")

    def age(self, days: int) -> None:
        super().age(days)
        self.kcal += days

    def grow(self, growth: float) -> None:
        super().grow(growth)
        days = round(growth * 2.1)
        self.kcal += days
        print(f"[make {self.name} grow and age for {days} days]")


def stats_outter_class(class_of_plant: type[Plant]) -> None:
    class_of_plant.data()


def ft_plant_types() -> None:
    print("=== Garden statistics ===")
    Plant.check_year_old(30)
    Plant.check_year_old(400)
    print()
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    stats_outter_class(rose)
    rose.bloom(8)
    rose.show()
    rose.data()
    print()
    print("=== Tree")
    tree = Tree("oaks", 200, 365, 5)
    stats_outter_class(tree)
    tree.produce_shade()
    stats_outter_class(tree)
    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow", 0)
    sunflower.bloom(30)
    sunflower.show()
    stats_outter_class(sunflower)
    print()
    print("=== Anonymous")
    myster = Plant.anonymous("Unknown plant")
    myster.data()


if __name__ == "__main__":
    ft_plant_types()
