class SecurePlant:
    """
    Represents a plant with protected attributes.

    The height and age are stored as private attributes and can only be
    modified through controlled setter methods to prevent invalid values.
    """
    def __init__(self, name, height, age):
        """
        Initialize a SecurePlant instance.

        Private attributes are initialized to 0, then validated values
        are assigned using the setter methods.

        :param name: Name of the plant
        :param height: Initial height in centimeters
        :param age: Initial age in days
        """
        self.name = name
        self.__height = 0
        self.__age_days = 0
        self.set_height(height)
        self.set_age(age)

    def set_height(self, height):
        """
        Set the plant's height with validation.

        Negative values are rejected for security reasons.

        :param height: New height in centimeters
        """
        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
            return
        self.__height = height

    def set_age(self, age):
        """
        Set the plant's age with validation.

        Negative values are rejected for security reasons.

        :param age: New age in days
        """
        if (age < 0):
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")
            return
        self.__age_days = age

    def get_height(self):
        """
        Get the current height of the plant.

        :return: Height in centimeters
        """
        return self.__height

    def get_age(self):
        """
        Get the current age of the plant.

        :return: Age in days
        """
        return self.__age_days


"""
Main security test.

Creates secure plants, attempts valid and invalid updates,
and displays the final stored values.
"""
print("=== Garden Security System ===")
Rose = SecurePlant("Rose", 25, 30)
Rose.__height = 44

print(f"Plant created: {Rose.name}")
print(f"Height updated: {Rose.get_height()}cm [OK]")
print(f"Age updated: {Rose.get_age()} days [OK]")
print()
Flower = SecurePlant("plant", -20, 9)
print()
print(f"Current plant: {Rose.name} ({Rose.get_height()}cm, "
      f"{Rose.get_age()} days)")
