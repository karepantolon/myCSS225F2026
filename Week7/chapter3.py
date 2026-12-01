"""Chapter 3 - The Sea Caves (Milestone 3 modules)"""
from chapter1 import new_state, ask


def confront_figure(state):
    """Confront module: the net-mender confesses and gives a cave charm."""
    if state["charm"]:
        print("\n'I've told you all I know.'")
        return
    print("\nThe net-mender confesses: she saw your uncle argue with the harbormaster.")
    state["charm"] = True
    print("She presses a cave charm into your hand.")


def left_cave(state):
    """Left cave module: dead end, the tide forces Enfys out and she loses supplies."""
    print("\nDead end. The tide rises and forces you out.")
    state["coins"] = 0
    print("You lose your supplies. Coins: 0")


def right_cave(state):
    """Right cave module: lantern decides between safe retreat and death.
    Returns True if Enfys survives."""
    if state["lantern"]:
        print("\nYour lantern shows a collapsing tunnel. You back out safely.")
        return True
    print("\nThe tunnel collapses. GAME OVER.")
    return False


def run(state=None):
    """Runs Chapter 3. Returns the next chapter number."""
    state = state or new_state()
    print("\n=== CHAPTER 3 ===")
    print("The tide had gone out farther than it should, leaving the rocks bare and the cave mouths gaping.")
    print("Three sea caves. A lone figure watches from the rocks.")
    while True:
        print("\nActions: 1) Confront figure  2) Left cave  3) Right cave  4) Middle cave  5) Back up cliff")
        action = ask("> ", ["1", "2", "3", "4", "5"])
        if action == "1":
            confront_figure(state)
        elif action == "2":
            left_cave(state)
        elif action == "3":
            if not right_cave(state):
                state["health"] = 100
                print("Restarting Chapter 3...")
        elif action == "4":
            return 4
        else:
            return 2


if __name__ == "__main__":
    print("Next chapter:", run())
