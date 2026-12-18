class Plant:
    growth_total = 0

    def __init__(self, name, height, days):
        self.name = name
        self.height = height
        self.days = days

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.days} days old")

    def grow(self, growth):
        self.height += growth
        Plant.growth_total += growth

    def age(self, days):
        self.days += days


def ft_plant_growth():
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25, 30)
    rose.show()
    days = range(1, 8)
    for day in days:
        print(f"=== Day {day} ===")
        rose.grow(0.8)
        rose.age(1)
        rose.show()
    print(f"Growth this week :{Plant.growth_total:.1f}cm")


if __name__ == "__main__":
    ft_plant_growth()
