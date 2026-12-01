"""Chapter 2 - The Dark Lighthouse (Milestone 3 modules)"""
from random import shuffle
from chapter1 import new_state, ask


def search_room(state):
    """Search module: finds the logbook page and brass key once."""
    if state["page"]:
        print("\nYou have already searched. Nothing else here.")
        return
    clues = ["Torn paper hides under the bed.", "A drawer was pried open.", "Ash in the stove."]
    shuffle(clues)
    print("\n" + clues[0])
    state["page"] = True
    state["key"] = True
    print("You find a torn logbook page and a brass key.")


def try_desk(state):
    """Desk module: opens only with the key and reveals the cave map."""
    if state["key"]:
        state["map"] = True
        print("\nThe key turns. Inside: a map of the sea caves.")
    else:
        print("\nThe desk is locked.")


def climb_tower():
    """Tower module: gives the first real clue."""
    print("\nAt the top the lamp is cold. The lens is missing. Someone took it.")


def follow_map(state):
    """Travel module: returns True if the map lets Enfys head to the shore."""
    if state["map"]:
        return True
    print("\nYou don't know where to look.")
    return False


def run(state=None):
    """Runs Chapter 2. Returns the next chapter number."""
    state = state or new_state()
    print("\n=== CHAPTER 2 ===")
    print("The path to the lighthouse was slick with salt. Somewhere above, a shutter banged in time with her heartbeat.")
    print("The door is unlocked. The keeper's room is ransacked. A locked desk sits under the window.")
    while True:
        print("\nActions: 1) Search room  2) Try desk  3) Climb tower  4) Follow map to shore  5) Return to village")
        action = ask("> ", ["1", "2", "3", "4", "5"])
        if action == "1":
            search_room(state)
        elif action == "2":
            try_desk(state)
        elif action == "3":
            climb_tower()
        elif action == "4":
            if follow_map(state):
                return 3
        else:
            return 1


if __name__ == "__main__":
    print("Next chapter:", run())
