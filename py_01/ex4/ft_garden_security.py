class Plant:
    growth_total: float = 0

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self._height = 0.0
        self.set_height(height)
        self._age = 0
        self.set_age(days)
        print(f"Plant created: {Plant.show(self)}")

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

    def set_age(self, days: int) -> bool:
        if int(days) < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("Age update rejected")
            return False
        else:
            self._age = int(days)
            return True

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> bool:
        if float(height) < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected\n")
            return False
        else:
            self._height = float(height)
            return True

    def get_height(self) -> float:
        return self._height


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    print("")
    if (rose.set_height(25)):
        print("Height updated: 25.0cm")
    if (rose.set_age(30)):
        print("Age updated: 30 days")
    print("")
    rose.set_height(-1)
    rose.set_age(-1)
    print("")
    print(f"Current state : {rose.show()}")


if __name__ == "__main__":
    ft_garden_security()
