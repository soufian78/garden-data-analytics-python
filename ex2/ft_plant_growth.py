class plant:
    """
    Represents a plant that can grow and age over time.

    Each plant has:
    - name: the plant's name
    - height: the current height in centimeters
    - age_days: the current age in days
    """
    def __init__(self, name, height, age):
        """
        Initialize a new plant.

        :param name: Name of the plant
        :param height: Initial height in centimeters
        :param age: Initial age in days
        """
        self.name = name
        self.height = height
        self.age_days = age

    def get_info(self):
        """
        Return the current status of the plant.

        :return: A formatted string with the plant name, height, and age.
        """
        return f"{self.name}: {self.height}cm, {self.age_days} days old"

    def grow(self):
        """
        Increase the plant's height by 1 cm.
        """
        self.height = self.height + 1

    def age(self):
        """
        Increase the plant's age by 1 day.
        """
        self.age_days = self.age_days + 1


"""
Main simulation.

Creates a plant, simulates one week of growth,
and displays the plant's status before and after the week.
"""
flower = plant("Rose", 25, 30)
before = flower.height
print("=== Day 1 ===")
print(flower.get_info())
for i in range(1, 7):
    flower.grow()
    flower.age()
print("=== Day 7 ===")
print(flower.get_info())
print(f"Growth this week: +{flower.height - before}cm")
