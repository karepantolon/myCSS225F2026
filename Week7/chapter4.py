"""Chapter 4 - The Smuggler's Hideout (Milestone 3 modules)"""
from random import shuffle
from chapter1 import new_state, ask


def fight(state):
    """Fight module: wins only with the charm AND the logbook page.
    Returns True if Enfys wins."""
    taunts = ["'You should have stayed on the ferry.'", "'Your uncle begged too.'"]
    shuffle(taunts)
    print("\nThe harbormaster sneers:", taunts[0])
    if state["charm"] and state["page"]:
        state["lens"] = True
        print("The charm glows and the page proves his guilt. He falls back. You take the lens.")
        return True
    print("You are overpowered. GAME OVER.")
    state["health"] = 100
    return False


def bargain():
    """Bargain module: returns True if Enfys accepts (bad ending)."""
    print("\nThe harbormaster offers a share of the profits.")
    if ask("Accept? (y/n): ", ["y", "n"]) == "y":
        print("BAD ENDING: Enfys joins the smugglers. GAME OVER.")
        return True
    print("He scowls. The offer is gone.")
    return False


def sneak(state):
    """Sneak module: grabs the lens and starts a chase."""
    state["lens"] = True
    print("\nYou slip past, grab the lens and run. Footsteps pound behind you.")


def retreat():
    print("\nYou back away. The lens stays hidden.")


def run(state=None):
    """Runs Chapter 4. Returns the next chapter number (0 = game ends)."""
    state = state or new_state()
    print("\n=== CHAPTER 4 ===")
    print("The cave breathed in and out like something alive. Water dripped, and beneath it, a faint metallic ringing.")
    print("Stolen goods line the walls. The lens sits in a crate. The harbormaster steps from the shadows.")
    while True:
        print("\nActions: 1) Fight  2) Bargain  3) Sneak around him  4) Retreat")
        action = ask("> ", ["1", "2", "3", "4"])
        if action == "1":
            if fight(state):
                return 5
        elif action == "2":
            if bargain():
                return 0
        elif action == "3":
            sneak(state)
            return 5
        else:
            retreat()
            return 3


if __name__ == "__main__":
    print("Next chapter:", run())
