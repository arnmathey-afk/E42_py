class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = float(height)
        self.age = int(age)

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def ft_garden_data():
    print("=== Garden Plant Registery ===")
    rose = Plant("Rose", 25, 30)
    rose.show()
    sunflower = Plant("Sunflower", 80, 45)
    sunflower.show()
    cactus = Plant("Cactus", 15, 120)
    cactus.show()


if __name__ == "__main__":
    ft_garden_data()
