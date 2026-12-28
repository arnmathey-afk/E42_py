class Plant:
    growth_total: float = 0

    def __init__(self, name: str, height: float, days: int):
        self.name = name
        self._height = height
        self._days = days
        print(f"Plant created : {Plant.show(self)}")

    def show(self) -> str:
        return (f"{self.name}: {self._height:.1f}cm, {self._days} days old")

    def grow(self, growth: float):
        self._height += growth
        Plant.growth_total += growth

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
