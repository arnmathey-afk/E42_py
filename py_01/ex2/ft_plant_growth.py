class Plant:
    growth_total: float = 0

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> str:
        return f"{self.name}: {self.height:.1f}cm, {self.days} days old"

    def grow(self, growth: float) -> None:

        self.height += growth
        Plant.growth_total += growth

    def age(self, days: int) -> None:
        self.days += days


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25, 30)
    print(rose.show())
    days = range(1, 8)
    for day in days:
        print(f"=== Day {day} ===")
        rose.grow(0.8)
        rose.age(1)
        print(rose.show())
    print(f"Growth this week :{round(Plant.growth_total, 2)}cm")


if __name__ == "__main__":
    ft_plant_growth()
