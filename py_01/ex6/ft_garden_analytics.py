class Plant:
    growth_total = 0

    @staticmethod
    def check_year_old(days):
        if days >= 365:
            print(f"Is {days} more than a year= -> True")
            return True
        else:
            print(f"Is {days} than a year= -> False")
            return False

    def __init__(self, name, height, days):
        self.name = name
        self._height = int(height)
        self._days = int(days)
        print(f"=== {self.__class__.__name__}")
        self.show()

    def show(self):
        return (f"{self.name}: {self._height:.1f}cm, {self._days} days old")

    def grow(self, growth):
        self._height += growth
        Plant.growth_total += growth

    def age(self, days):
        self.__days += days

    def set_age(self, days):
        if days < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days
            print(f"Age updated: {days} days")

    def set_height(self, height):
        if height < 0:
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected\n")
        else:
            self._height = height
            print(f"Height updated: {height}cm")


class Flower(Plant):
    def __init__(self, name, height, days, color):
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
    def __init__(self, name, height, days, trunk_diameter):
        self.trunk_diameter = trunk_diameter
        self.shade = 0
        super().__init__(name, height, days)

    def show(self):
        print(super().show())
        print(f"Trunk diameter : {self.trunk_diameter:.1f}cm")

    def produce_shade(self, shade):
        self.shade = int(shade)
        print(f"[asking the {self.name} to produce shade]")
        if self.shade == 1:
            print(f"Tree {self.name} has a shade of :")
            print(f"{self._height:.1f}cm long")
            print(f"{self.trunk_diameter:.1f}cm wide.")
        else:
            print(f"Tree {self.name} produces not a shade!")


class Vegetable(Plant):
    def __init__(self, name, height, days, harvest_season, nutritional_value):
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        super().__init__(name, height, days)

    def show(self):
        print(super().show())
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritionnal value: {self.nutritional_value}")

    def grow(self, days):
        self.nutritional_value += days
        self._days += days
        self._height += 2.1 * days
        print(f"[make {self.name} grow and age for {days} days]")
        self.show()


def ft_plant_types():
    print("=== Garden statistics ===")
    Plant.check_year_old(1222)
    # rose = Flower("Rose", 15, 10, "red")
    # rose.bloom()
    # rose.show()
    # print()
    # tree = Tree("oaks", 200, 365, 5)
    # tree.produce_shade(1)
    # print()
    # vegie = Vegetable("Tomato", 5, 10, "April", 0)
    # vegie.grow(20)


if __name__ == "__main__":
    ft_plant_types()
