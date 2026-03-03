if __name__ == "__main__":
    """
    Main execution block of the program.

    This block runs only when the file is executed directly (not imported
    as a module). It initializes plant data and prints a formatted
    welcome message showing the plant's name, height, and age.
    """
    plant = "Rose"
    height = 25
    age_days = 30
    print("=== Welcome to My Garden ===")
    print(f"Plant: {plant}")
    print(f"Height: {height}cm")
    print(f"Age: {age_days} days")
    print()
    print("=== End of Program ===")
