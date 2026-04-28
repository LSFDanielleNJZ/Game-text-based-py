import data_module
import randomizer
import characters
import utility

def game():
    state = utility.GameState()

    crew = [
        characters.Engineer("Engineer"),
        characters.Medic("Medic"),
        characters.Security("Security"),
        characters.Scientist("Scientist")
    ]

    print("🚀 SPACE OUTPOST: SURVIVAL LOG STARTED")

    while True:

        room = randomizer.random_room()
        event = randomizer.random_event()
        item = randomizer.random_item(room)

        print(f"\n📍 Room: {room}")
        print(f"⚠ Event: {event}")

        print("\nCrew reports:")
        for c in crew:
            c.speak()

        print("\nActions:")
        print("1. Fix System")
        print("2. Ignore Event")
        print("3. Scan Item")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            utility.change_energy(state, +10)
            utility.change_reputation(state, +1)
            print("System stabilized.")

        elif choice == "2":
            utility.change_energy(state, -20)
            print("Situation worsened!")

        elif choice == "3":
            utility.add_item(state, item)
            print(f"Collected: {item}")

        elif choice == "4":
            print("Exiting mission...")
            break

        # WIN / LOSE CONDITIONS
        if utility.lose_condition(state):
            print("\n💀 GAME OVER: Station collapsed")
            break

        if utility.win_condition(state):
            print("\n🏆 YOU SURVIVED THE OUTPOST!")
            break

game()