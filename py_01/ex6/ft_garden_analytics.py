class Plant:
    growth_total: float = 0

    @staticmethod
    def check_year_old(days: int) -> bool:
        if int(days) >= 365:
            print(f"Is {days} more than a year= -> True")
            return True
        else:
            print(f"Is {days} more than a year= -> False")
            return False

    @classmethod
    def anonymous(cls, name: str) -> "Plant":
        cls.__name__ = "Anonymous"
        return cls(name, 0, 0)

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.set_height(float(height))
        self.set_age(int(days))
        self.grow_c = 0
        self.age_c = 0
        self.show_c = 0
        print(f"=== {self.__class__.__name__}")
        self.show()

    def show(self) -> None:
        self.show_c += 1
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self, s_growth: float) -> None:
        growth = float(s_growth)
        self.grow_c += 1
        self._height += float(growth)
        self.age(int(growth))
        self.growth_total += float(growth)

    def age(self, s_days: int) -> None:
        days = int(s_days)
        self.age_c += 1
        self._age += days
        print(f"Age updated: {days} days")

    def set_age(self, days: int) -> None:
        if int(days) < 0:
            self._age = 0
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = int(days)
            print(f"Age updated: {days} days")

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if float(height) < 0:
            self._height = 0
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected\n")
        else:
            self._height = float(height)
            print(f"Height updated: {height}cm")

    def get_height(self) -> float:
        return self._height
    
    def stats(self) -> None:
        print(f"[Statistics for {self.name}]")
        print("Stats:")
        print(f"{self.grow_c} grow, {self.age_c} age, {self.show_c} show")


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 days: int, color: str) -> None:
        self.color = color
        self.blooming = 0
        super().__init__(name, height, days)

    def bloom(self, growth: float) -> None:
        super().grow(growth)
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
    shadow = 0

    def __init__(self, name: str, height: float,
                 days: int, trunk_diameter: int) -> None:
        self.trunk_diameter = trunk_diameter
        self.shade = 0
        super().__init__(name, height, days)

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter : {self.trunk_diameter:.1f}cm")

    def stats(self) -> None:
        super().stats()
        print(f"{Tree.shadow} shade")

    def produce_shade(self, shade: int) -> None:
        Tree.shadow += 1
        self.shade = int(shade)
        print(f"[asking the {self.name} to produce shade]")
        if self.shade == 1:
            print(f"Tree {self.name} has a shade of :", end=" ")
            print(f"{self._height:.1f}cm long", end=" ")
            print(f"{self.trunk_diameter:.1f}cm wide.")
        else:
            print(f"Tree {self.name} produces not a shade!")


class Seed(Flower, Plant):
    def __init__(self, name: str, height: float, days: int,
                 color: str, seeds: int) -> None:
        self.seeds = int(seeds)
        super().__init__(name, height, days, color)

    def bloom(self, growth: float) -> None:
        super().grow(float(growth))
        super().set_age(int(float(growth) / 2.1))
        self.blooming += 1
        print(f"[asking the {self.name} to grow and bloom and age]")
        self.seeds += 42 * self.blooming

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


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
        self.kcal += int(days)
        
    def grow(self, growth: float) -> None:
        super().grow(growth)
        days = int(float(growth) * 2.1)
        self.kcal += days
        print(f"[make {self.name} grow and age for {days} days]")


def ft_plant_types() -> None:
    print("=== Garden statistics ===")
    Plant.check_year_old(400)
    Plant.check_year_old(200)
    print()
    rose = Flower("Rose", 15, 10, "red")
    rose.bloom(14)
    rose.show()
    rose.stats()
    print()
    tree = Tree("oaks", 200, 365, 5)
    tree.stats()
    tree.produce_shade(1)
    tree.stats()
    print()
    vegie = Vegetable("Tomato", 5, 10, "April")
    vegie.grow(20)
    vegie.stats()
    print()
    sunflower = Seed("Sunflower", 80, 45, "yellow", 0)
    sunflower.show()
    sunflower.grow(20)
    sunflower.show()
    sunflower.bloom(40)
    sunflower.show()
    sunflower.stats()
    print()
    myster = Plant.anonymous("Unknown plant")
    myster.show()
    myster.stats()


if __name__ == "__main__":
    ft_plant_types()
