class plant:
    """
    Represents a plant created by the plant factory.

    Each plant stores:
    - name: plant name
    - height: plant height in centimeters
    - age_days: plant age in days
    """
    def __init__(self,  name, height, age):
        """
        Initialize a new plant.

        :param name: Name of the plant
        :param height: Height in centimeters
        :param age: Age in days
        """
        self.name = name
        self.height = height
        self.age_days = age

    def get_info(self):
        """
        Return a formatted description of the plant.

        :return: A string in the format:
                 'Created: Name (Heightcm, Age days)'
        """
        return f"Created: {p.name} ({p.height}cm, {p.age_days} days)"


"""
Main program.

Creates several plants using the plant factory
and displays their information.
"""
garden = [plant("Rose", 25, 30),
          plant("Oak", 200, 365),
          plant("Cactus", 5, 90),
          plant("Sunflower", 80, 45),
          plant("Fern", 15, 120)]
i = 0
print("=== Plant Factory Output ===")
for p in garden:
    print(p.get_info())
    i += 1
print()
print(f"Total plants created: {i}")
