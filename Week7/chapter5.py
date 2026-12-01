"""Chapter 5 - The Light Returns (Milestone 3 modules)"""
from random import shuffle
from chapter1 import new_state, ask


def install_lens(state):
    """Install module: relights the lamp and wins the game."""
    state["lamp_lit"] = True
    print("\nThe lens clicks into place. The lamp blazes. The harbormaster is exposed.")
    print("YOU WIN.")


def show_page(state):
    """Show-page module: villagers confirm the truth if Enfys has the page."""
    if state["page"]:
        print("\nThe villagers read the page. They confirm the truth and honor your uncle.")
    else:
        print("\nYou have nothing to show.")


def hesitate():
    print("\nYou freeze. A ship runs aground in the fog. BAD ENDING. Restarting at the tower...")


def epilogue(state):
    """Free-roam module: talk to locals or take tasks as the new keeper."""
    lines = ["'Good to see the light again.'", "'Your uncle would be proud.'", "'Fog's thinning, keeper.'"]
    while True:
        choice = ask("\nEpilogue: 1) Talk  2) Task  3) Leave: ", ["1", "2", "3"])
        if choice == "1":
            shuffle(lines)
            print(lines[0])
        elif choice == "2":
            state["coins"] += 10
            print("You trim the wick and polish the lens. Coins:", state["coins"])
        else:
            return


def stay_as_keeper(state):
    if state["lamp_lit"]:
        epilogue(state)
        return True
    print("\nThe lamp must burn first.")
    return False


def run(state=None):
    """Runs Chapter 5. Returns 0 when the game ends."""
    state = state or new_state()
    print("\n=== CHAPTER 5 ===")
    print("The lens was heavy and cold in her arms. Above her, the fog pressed against the glass, waiting.")
    print("The villagers watch from the cliff path. A ship's horn sounds in the dark.")
    while True:
        print("\nActions: 1) Install lens  2) Show logbook page  3) Hesitate  4) Stay as keeper  5) End game")
        action = ask("> ", ["1", "2", "3", "4", "5"])
        if action == "1":
            install_lens(state)
        elif action == "2":
            show_page(state)
        elif action == "3":
            hesitate()
        elif action == "4":
            stay_as_keeper(state)
        else:
            return 0


if __name__ == "__main__":
    print("Game over." if run() == 0 else "")
