class Plant:
    growth_total: float = 0

    def __init__(self, name: str, height: float, days: int):
        self.name = name
        self.height = float(height)
        self.days = days
        print(f"Created : {Plant.show(self)}")

    def show(self) -> str:
        return (f"{self.name}: {self.height:.1f}cm, {self.days} days old")

    def grow(self, growth: float):
        self.height += growth
        Plant.growth_total += growth

    def age(self, days: int):
        self.days += days


def ft_plant_factory():
    print("=== Plant Factory Output ===")
    Plant("Rose", 25, 30)
    Plant("Oak", 200, 365)
    Plant("Cactus", 5, 90)
    Plant("Sunflower", 80, 45)
    Plant("Fern", 15, 120)


if __name__ == "__main__":
    ft_plant_factory()
