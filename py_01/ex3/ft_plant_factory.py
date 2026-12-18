class Plant:
    growth_total = 0

    def __init__(self, name, height, days):
        self.name = name
        self.height = height
        self.days = days

    def show(self):
        return (f"{self.name}: {self.height:.1f}cm, {self.days} days old")

    def grow(self, growth):
        self.height += growth
        Plant.growth_total += growth

    def age(self, days):
        self.days += days

    def create(self):
        print(f"Created: {Plant.show(self)}")


def ft_plant_factory():
    print("=== Plant Factory Output ===")
    Plant.create("Rose", 25, 30)
    oak = Plant.create("Oak", 200, 365)
    cactus = Plant.create("Cactus", 5, 90)
    sunflower = Plant.create("Sunflower", 80, 45)
    fern = Plant.create("Fern", 15, 120)


if __name__ == "__main__":
    ft_plant_factory()
