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
        print(f"Plant created : {Plant.show(self)}")

    def show(self) -> str:
        res = (f"{self.name}: {self.get_height():.1f}cm, "
               f"{self.get_age()} days old")
        return (res)

    def grow(self, s_growth: float) -> None:
        growth = float(s_growth)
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


def ft_garden_security() -> None:
    print("=== Garden security System ===")
    rose = Plant("Rose", -2, 10)
    print("")
    rose.set_height(float(input("whats the new height: ")))
    rose.set_age(30)
    print("")
    rose.set_height(-1)
    rose.set_age(-1)
    print("")
    print(f"Current state : {rose.show()}")


if __name__ == "__main__":
    ft_garden_security()
