class Plant:
    """
    Base class representing a generic plant.

    Stores the common attributes shared by all plants:
    - name
    - height (in centimeters)
    - age (in days)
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
        self.age = age

    def grow(self):
        """
        Increase the plant's height by 1 cm.
        """
        self.height += 1

    def get_info(self):
        """
        Return a short description of the plant.

        :return: A string describing the plant
        """
        return f"- {self.name}: {self.height}cm"


class FloweringPlant(Plant):
    """
    A plant that can produce flowers.

    Inherits from Plant and adds:
    - color
    - blooming status
    """
    def __init__(self, name, height, age, color, blooming):
        """
        Initialize a FloweringPlant.

        :param name: Name of the plant
        :param height: Height in centimeters
        :param age: Age in days
        :param color: Flower color
        :param blooming: True if the plant is blooming, False otherwise
        """
        super().__init__(name, height, age)
        self.color = color
        self.blooming = blooming

    def get_info(self):
        """
        Return a description including flower information.

        :return: A formatted string with color and blooming state
        """
        state = "blooming" if self.blooming else "not blooming"
        return (f"- {self.name}: {self.height}cm, "
                f"{self.color} flowers ({state})")


class PrizeFlower(FloweringPlant):
    """
    A special flowering plant that has prize points.

    Inherits from FloweringPlant and adds:
    - prize score
    """
    def __init__(self, name, height, age, color, blooming, prize):
        """
        Initialize a PrizeFlower.

        :param name: Name of the plant
        :param height: Height in centimeters
        :param age: Age in days
        :param color: Flower color
        :param blooming: Blooming status
        :param prize: Prize points
        """
        super().__init__(name, height, age, color, blooming)
        self.prize = prize

    def get_info(self):
        """
        Return a description including prize information.

        :return: A formatted string including prize points
        """
        state = "blooming" if self.blooming else "not blooming"
        return (f"- {self.name}: {self.height}cm, "
                f"{self.color} flowers ({state}), Prize points: {self.prize}")


class GardenManager:
    """
    Manages multiple gardens and tracks global statistics.

    Attributes:
    - total: total number of gardens created
    - gardens: list of all GardenManager instances
    """
    total = 0
    gardens = []

    class GardenStats:
        """
        Helper class that tracks statistics for one garden.

        Tracks:
        - plants_added
        - total_growth
        - counts of regular, flowering, and prize plants
        """
        def __init__(self):
            self.plants_added = 0
            self.total_growth = 0
            self.regular_count = 0
            self.flowering_count = 0
            self.prize_count = 0

        def record_add(self, plant):
            """
            Record that a plant was added and update type counters.
            """
            self.plants_added += 1
            if isinstance(plant, PrizeFlower):
                self.prize_count += 1
            elif isinstance(plant, FloweringPlant):
                self.flowering_count += 1
            elif isinstance(plant, Plant):
                self.regular_count += 1

        def growth(self, mount):
            """
            Add growth amount to total growth.
            """
            self.total_growth += mount

    def __init__(self, owner):
        """
        Create a new garden for a given owner.
        """
        self.owner = owner
        self.plants = []
        self.stats = GardenManager.GardenStats()

        GardenManager.total += 1
        GardenManager.gardens += [self]

    def add_plant(self, plant):
        """
        Add a plant to this garden and update statistics.
        """
        self.plants += [plant]
        self.stats.record_add(plant)
        return f"Added {plant.name} to {self.owner}'s garden"

    def grow_all(self):
        """
        Make all plants in the garden grow by 1 cm.
        """
        print(f"{self.owner} is helping all plants grow...")
        for p in self.plants:
            p.grow()
            self.stats.growth(1)
            print(f"{p.name} grew 1cm")

    def report(self):
        """
        Print a full report of the garden and its statistics.
        """
        print(f"=== {self.owner}'s Garden Report ===")
        print("Plants in garden:")
        for p in self.plants:
            print(p.get_info())
        print()
        print(f"Plants added: {self.stats.plants_added}, "
              f"Total growth: {self.stats.total_growth}cm")
        print(f"Plant types: {self.stats.regular_count} regular, "
              f"{self.stats.flowering_count} flowering, "
              f"{self.stats.prize_count} prize flowers")

    @staticmethod
    def validate_height(height):
        """
        Validate that a plant height is positive.
        """
        return height > 0

    @classmethod
    def create_garden_network(cls):
        """
        Build and display a score board for all gardens.

        The score is based on plant heights and prize points.
        """
        scores = {}
        for g in cls.gardens:
            score = 0
            for p in g.plants:
                score += p.height
                if isinstance(p, PrizeFlower):
                    score += p.prize
            scores[g.owner] = score
        print("Garden scores - ", end="")
        first = True
        for name, score in scores.items():
            if not first:
                print(", ", end="")
            print(f"{name}: {score+30}", end="")
            first = False
        print()
        print(f"Total gardens managed: {cls.total}")


print("=== Garden Management System Demo ===")
pls = [Plant("Oak Tree", 100, 1825),
       FloweringPlant("Rose", 25, 30, "red", "Blooming"),
       PrizeFlower("Sunflower", 50, 45, "Yellow", "Blooming", 10)]
print()
g1 = GardenManager("Alice")
g2 = GardenManager("Bob")
g2.add_plant(Plant("Flower", 62, 23))
for p in pls:
    print(g1.add_plant(p))
print()
g1.grow_all()
print()
g1.report()
print()
print(f"Height validation test: {g1.validate_height(pls[0].height)}")
g1.create_garden_network()
