print("Character Creation")

# Loop until the player provides a valid name
while True:
    name = input("Enter your character's name: ")
    if name.strip() == "":
        print("Your character must have a name! Try again.")
    else:
        break  # Valid name received, exit the name loop

# Loop until the player allocates all stats legally
while True:
    try:

        # Prompt the player for numbers; strings will trigger the ValueError below
        strength = int(input("Enter Strength (1-10): "))
        dexterity = int(input("Enter Dexterity (1-10): "))
        intelligence = int(input("Enter Intelligence (1-10): "))
    except ValueError:
        # Runs if the player types letters, symbols, or leaves a stat blank
        print("Invalid input. Please enter numbers for the stats.")
        continue

    # Validate that every single stat falls within the allowed 1 to 10 range
    if not (1 <= strength <= 10 and 1 <= dexterity <= 10 and 1 <= intelligence <= 10):
        print("Each individual stat must be between 1 and 10. Please try again.")
        continue

    # Calculate the total cost of the chosen stats
    total_points = strength + dexterity + intelligence
    if total_points > 15:
        print(f"You have exceeded the maximum available points! Total points: {total_points} (Max: 15).")
        print("Please try again.")
        continue  # Restart the stat allocation loop

    # Displays the finalized sheet if all checks above passed successfully
    print("Character Created Successfully!")
    print(f"Name: {name}")
    print(f"Strength: {strength}")
    print(f"Dexterity: {dexterity}")
    print(f"Intelligence: {intelligence}")
    print(f"Total Points Used: {total_points}/15")
    break  # Exit the main game loop
