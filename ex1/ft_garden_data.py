class Plant:
    """
    Represents a plant in the garden.

    Each Plant object stores basic information about a plant:
    - name: the plant's name
    - height: the plant's height in centimeters
    - age_days: the plant's age in days
    """
    def __init__(self, name, height, age):
        """
        Initialize a new Plant instance.

        :param name: Name of the plant
        :param height: Height of the plant in centimeters
        :param age: Age of the plant in days
        """
        self.name = name
        self.height = height
        self.age_days = age

    def get_info(self):
        """
        Return a formatted string describing the plant.

        :return: A string in the form:
                 'PlantName:Heightcm, Age days old'
        """
        return f"{i.name}:{i.height}cm, {i.age_days} days old"


"""
Main program section.

Creates a small garden with several Plant objects and
prints their information to the screen.
"""
print("=== Garden Plant Registry ===")
garden = [Plant("Rose", 25, 30),
          Plant("Sunflower", 80, 45),
          Plant("Cactus", 15, 120)]
for i in garden:
    print(i.get_info())
