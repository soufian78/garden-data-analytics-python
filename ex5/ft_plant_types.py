class Plant:
    """
    Base class representing a generic plant.

    Stores common attributes shared by all plants:
    - name
    - height (in centimeters)
    - age_days (in days)
    """
    def __init__(self, name, height, age):
        """
        Initialize a Plant.

        :param name: Name of the plant
        :param height: Height in centimeters
        :param age: Age in days
        """
        self.name = name
        self.height = height
        self.age_days = age


class Flower(Plant):
    """
    Represents a flower.
    Inherits from Plant and adds:
    - color
    - ability to bloom
    """

    def __init__(self, name, height, age, color):
        """
        Initialize a Flower.

        :param name: Name of the flower
        :param height: Height in centimeters
        :param age: Age in days
        :param color: Flower color
        """
        super().__init__(name, height, age)
        self.color = color

    def get_info(self):
        """
        Display information about the flower.
        """
        print(f"{self.name} (Flower): "
              "{self.height}cm, {self.age_days} days, {self.color} color")

    def bloom(self):
        """
        Display a message showing that the flower is blooming.
        """
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    """
    Represents a tree.

    Inherits from Plant and adds:
    - trunk_diameter
    - ability to produce shade
    """
    def __init__(self, name, height, age, trunk_diameter):
        """
        Initialize a Tree.

        :param name: Name of the tree
        :param height: Height in centimeters
        :param age: Age in days
        :param trunk_diameter: Trunk diameter in centimeters
        """
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def get_info(self):
        """
        Display information about the tree.
        """
        print(f"{self.name} (Tree): "
              f"{self.height}cm, {self.age_days} days, "
              f"{self.trunk_diameter}cm diameter")

    def produce_shade(self):
        """
        Display the estimated shade produced by the tree.

        The shade is calculated from the trunk diameter.
        """
        print(f"{self.name} provides "
              f"{int(self.trunk_diameter * 1.56)}"
              " square meters of shade")


class Vegetable(Plant):
    """
    Represents a vegetable plant.

    Inherits from Plant and adds:
    - harvest_season
    - nutritional_value
    """
    def __init__(self, name, height, age,
                 harvest_season, nutritional_value):
        """
        Initialize a Vegetable.

        :param name: Name of the vegetable
        :param height: Height in centimeters
        :param age: Age in days
        :param harvest_season: Season when it is harvested
        :param nutritional_value: Main vitamin or nutrient
        """
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def get_info(self):
        """
        Display information about the vegetable.
        """
        print(f"{self.name} (Vegetable): "
              f"{self.height}cm, {self.age_days} days, "
              f"{self.harvest_season} harvest")

    def get_nutritional_value(self):
        """
        Display the main nutritional value of the vegetable.
        """
        print(f"{self.name} is rich in vitamin {self.nutritional_value}")


"""
Main demonstration.

Creates different plant types and displays their
specific information and behaviors.
"""
Rose = Flower("Rose", 25, 30, "red")
Oak = Tree("Oak", 500, 1825, 50)
Tomato = Vegetable("Tomato", 80, 90, "summer", 'c')
print("=== Garden Plant Types ===")
print()
Rose.get_info()
Rose.bloom()
print()
Oak.get_info()
Oak.produce_shade()
print()
Tomato.get_info()
Tomato.get_nutritional_value()
