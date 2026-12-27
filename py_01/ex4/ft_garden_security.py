class Plant:
    growth_total = 0

    def __init__(self, name, height, days):
        self.name = name
        self.__height = height
        self.__days = days
        print(f"Plant created : {Plant.show(self)}")

    def show(self):
        return (f"{self.name}: {self.__height:.1f}cm, {self.__days} days old")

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


def ft_garden_security():
    print("=== Garden security System ===")
    rose = Plant("Rose", 15, 10)
    print("")
    rose.set_height(25)
    rose.set_age(30)
    print("")
    rose.set_height(-1)
    rose.set_age(-1)
    print("")
    print(f"Current state : {rose.show()}")
if __name__ == "__main__":
    ft_garden_security()
