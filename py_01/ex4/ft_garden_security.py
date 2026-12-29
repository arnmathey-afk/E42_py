class Plant:
    growth_total: float = 0

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.set_height(float(height))
        self.set_age(int(days))
        print(f"Plant created : {Plant.show(self)}")

    def show(self) -> str:
        return (f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self, growth: float) -> None:

        self._height += growth
        Plant.growth_total += growth

    def age(self, days: int) -> None:
        self._age += days

    def set_age(self, days: int) -> None:
        if int(days) < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = days
            print(f"Age updated: {days} days")

    def get_age(self):
        print(f"{self.name} is {self._age} days old")

    def set_height(self, height: float) -> None:
        if float(height) < 0:
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected\n")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def get_height(self):
        print(f"{self.name} is {self._height}cm")

def ft_garden_security() -> None:
    print("=== Garden security System ===")
    rose = Plant("Rose", 15, 10)
    print("")
    
    rose.set_height(input("whats the new height: "))
    rose.set_age(30)
    print("")
    rose.set_height(-1)
    rose.set_age(-1)
    print("")
    print(f"Current state : {rose.show()}")


if __name__ == "__main__":
    ft_garden_security()
