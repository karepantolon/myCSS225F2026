"""Chapter 1 - Arrival in Harrowmere (Milestone 3 modules)"""
from random import shuffle

npcName = ""
response = ""


def new_state():
    return {"name": "Enfys", "health": 100, "coins": 0, "lantern": False,
            "page": False, "key": False, "map": False, "charm": False,
            "lens": False, "lamp_lit": False}


def ask(prompt, valid):
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid:
            return choice
        print("Please choose one of:", ", ".join(valid))


def villager(state):
    """Talk module: random local tells their version of the uncle's death."""
    global npcName, response
    versions = {
        "Dexter": "The innkeeper: 'Your uncle drowned. Sad, but the sea takes what it wants.'",
        "Ryan": "The baker: 'He was sick for weeks. Never left that tower.'",
        "Dawn": "The net-mender: 'Drowned? Ha. Ask who he argued with that night.'",
    }
    greetings = ["Hi", "Are you a hero?", "Are you from this village?"]
    npcNameChoice = list(versions.keys())
    shuffle(npcNameChoice)
    npcName = npcNameChoice[0]
    shuffle(greetings)
    print(f"\n{npcName}: {greetings[0]}. Want to talk?")
    if ask("Talk? (y/n): ", ["y", "n"]) == "y":
        response = versions[npcName]
        print(response)
    else:
        print(f"{npcName}: Goodbye.")


def task(state):
    """Task module: haul crates for the harbormaster."""
    tasks = ["Haul crates for the harbormaster (+15 coins and a lantern)",
             "Mend a torn net (+5 coins)"]
    print("\nTasks available:")
    for i, t in enumerate(tasks, 1):
        print(f"  {i}. {t}")
    pick = ask("Choose 1, 2 or 0 to decline: ", ["0", "1", "2"])
    if pick == "1":
        state["coins"] += 15
        state["lantern"] = True
        print("The harbormaster nods and hands you a lantern. Coins:", state["coins"])
    elif pick == "2":
        state["coins"] += 5
        print("A small job, a small payment. Coins:", state["coins"])
    else:
        print("'Come back when you need work.'")


def stay(state):
    """Stay module: rest at the inn and read the notice board."""
    state["health"] = 100
    print("\nYou rest at the inn. Health restored to 100.")
    print("Notice board: 'LIGHTHOUSE DARK. KEEPER MISSING. STAY INDOORS AFTER DUSK.'")


def travel():
    """Travel module: returns True if Enfys climbs to the lighthouse."""
    return ask("\nClimb the cliff path to the lighthouse? (y/n): ", ["y", "n"]) == "y"


def run(state=None):
    """Runs Chapter 1. Returns the next chapter number."""
    state = state or new_state()
    print("\n=== CHAPTER 1 ===")
    print("The ferry left Enfys on the dock without a word. Behind her, the fog swallowed the sea whole.")
    print("Harrowmere at dusk. Doors bolted. The lighthouse stands dark on the cliff.")
    while True:
        print("\nActions: 1) Talk to locals  2) Take on tasks  3) Stay at inn  4) Climb cliff path")
        action = ask("> ", ["1", "2", "3", "4"])
        if action == "1":
            villager(state)
        elif action == "2":
            task(state)
        elif action == "3":
            stay(state)
        elif travel():
            return 2


if __name__ == "__main__":
    print("Next chapter:", run())
