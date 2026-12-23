class Plant:
    growth_total = 0

    def show(self):
        return (f"{self.name}: {self.__height:.1f}cm, {self.__days} days old")

    def __init__(self, name, height, days):
        self.name = name
        self.__height = height
        self.__days = days
        print(f"Plant created : {self.show()}")

    def grow(self, growth):
        self.__height += growth
        Plant.growth_total += growth

    def age(self, days):
        self.__days += days

    def set_age(self, days):
        if days < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
        else:
            self.__days = days
            print(f"Age updated: {days} days")

    def set_height(self, height):
        if height < 0:
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected\n")
        else:
            self.__height = height
            print(f"Height updated: {height}cm")

class Flower(Plant):
    def __init__(self, name, height, days, color):
        super().__init__(name, height, days)
        self.color = color
        self.blooming = 0
        Flower.show(self)

    def bloom(self):
        self.blooming = 1
        print(f"[asking the {self.name} to bloom]")

    def show(self):
        print(f" Color: {self.color}")
        if self.blooming == 1:
            print(f" {self.name} is blooming beautifully")
        else:
            print(f" {self.name} has not bloomed yet")

class Tree(Plant):
    def __init__(self,name, height, days, trunk_diameter):
        super().__init__(name, height, days)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self, shade):
        print(f"Tree {self.name} now produces a shade of {self.__height}cm long and {self.trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name, height, days, harvest_season, nutritional_value):
        super().__init__(self, name, height, days)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self, days):
        pass


def ft_plant_types():
    print("=== Garden plant types ===")
    rose = Flower("Rose", 15, 10, "red")
    rose.bloom()
    rose.show()



if __name__ == "__main__":
    ft_plant_types()
