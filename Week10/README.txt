THE LIGHTHOUSE OF HARROWMERE
Technical Documentation (Final Project)
Author: Aman Osmonov

======================================================================
1. WHERE THE CODE IS HOSTED
======================================================================
Repository: [insert GitHub/GitLab URL here]
Branch: main
Local layout (all files must sit in ONE folder):

  harrowmere/
    game.py       main loop, links the chapters
    chapter1.py   Arrival in Harrowmere + shared helpers
    chapter2.py   The Dark Lighthouse
    chapter3.py   The Sea Caves
    chapter4.py   The Smuggler's Hideout
    chapter5.py   The Light Returns
    README.txt    this file

======================================================================
2. EXTERNAL SERVICES
======================================================================
None. The game runs offline, uses no database, no network calls, no
API keys and no third-party packages. Game state lives in memory and
is lost when the program exits (there is no save file).

======================================================================
3. LANGUAGES AND TECHNOLOGIES
======================================================================
- Python 3 (console / text-based game)
- Standard library only: random (shuffle)
- Design artifacts: flowcharts (Milestone 2), generated with Graphviz

======================================================================
4. SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS
======================================================================
- Python 3.8 or newer (tested with Python 3)
- Windows, macOS or Linux
- Any terminal or command prompt, or an IDE console (IDLE, VS Code,
  PyCharm)
- Keyboard input only. No GUI, no extra disk space, no internet.

======================================================================
5. CODING AND NAMING CONVENTIONS
======================================================================
- One file per chapter: chapterN.py. Each file has a module docstring.
- Functions: snake_case, one function per player action
  (search_room, try_desk, left_cave, install_lens ...).
- Every chapter exposes run(state=None). It returns the NEXT chapter
  number; 0 means the game ends.
- Game data is shared through one dictionary, "state". Keys are
  lowercase: name, health, coins, lantern, page, key, map, charm,
  lens, lamp_lit.
- Two module-level globals, npcName and response, in chapter1.py use
  camelCase to match the Milestone 3 example.
- Player input goes through ask(prompt, valid), which keeps asking
  until the answer is valid.
- Each file can run alone: if __name__ == "__main__": ...

======================================================================
6. HOW TO RUN / BUILD / DEPLOY
======================================================================
Build: none. Python is interpreted.
Deploy: copy the harrowmere folder to the target machine. Keep all
.py files together, because chapters 2-5 import new_state and ask
from chapter1.py.

Check Python:   python --version      (or python3 --version)

Troubleshooting for administrators:
- ModuleNotFoundError: chapter1 -> run the command from inside the
  harrowmere folder, or the files were separated.
- "python is not recognized" -> install Python 3 and tick "Add to
  PATH", or use python3.
- SyntaxError -> Python 2 is being used; run with Python 3.
- Game ends with GAME OVER -> expected (see Chapter 3 right cave,
  Chapter 4 fight/bargain); it is not a crash.
- Typos at a prompt -> expected; ask() repeats the question.

======================================================================
7. ARCHITECTURE OVERVIEW
======================================================================
game.py creates the state with chapter1.new_state() and loops:

    current = 1
    while current:
        current = chapters[current].run(state)

Each chapter's run() shows an intro, then loops over a menu of
actions. Each action is a separate function (a "module" from
Milestone 3). When the player leaves, run() returns the next chapter.

Flow between chapters (from the Milestone 2 flowcharts):
  Ch1 -> Ch2 (climb cliff path)
  Ch2 -> Ch1 (return to village) or Ch3 (follow map; needs map)
  Ch3 -> Ch2 (back up cliff) or Ch4 (middle cave)
  Ch4 -> Ch3 (retreat) or Ch5 (win fight / sneak) or 0 (bad ending)
  Ch5 -> 0 (end game)

Dependencies: chapter2..5 -> chapter1 (new_state, ask). Nothing else.

Progress flags and what sets them:
  lantern  chapter1 task()          needed in chapter3 right_cave()
  page     chapter2 search_room()   needed in chapter4 fight(), ch5
  key      chapter2 search_room()   needed in chapter2 try_desk()
  map      chapter2 try_desk()      needed in chapter2 follow_map()
  charm    chapter3 confront_figure() needed in chapter4 fight()
  lens     chapter4 fight()/sneak() the item for chapter5
  lamp_lit chapter5 install_lens()  needed for the epilogue

======================================================================
8. FUNCTION REFERENCE (WHERE THINGS LIVE)
======================================================================
chapter1.py
  Globals: npcName, response
  new_state()            -> dict with starting values
  ask(prompt, valid)     -> validated lowercase input string
  villager(state)        random NPC (shuffle), asks "Talk? y/n"
  task(state)            pick a task; coins / lantern
  stay(state)            health = 100, notice board
  travel()               -> True if player climbs to lighthouse
  run(state=None)        -> 2

chapter2.py
  search_room(state)     page = key = True (once)
  try_desk(state)        map = True if key
  climb_tower()          clue: lamp cold, lens missing
  follow_map(state)      -> True if map
  run(state=None)        -> 1 or 3

chapter3.py
  confront_figure(state) charm = True
  left_cave(state)       coins = 0
  right_cave(state)      -> True if lantern, else False (game over)
  run(state=None)        -> 2 or 4

chapter4.py
  fight(state)           -> True if charm and page; lens = True
  bargain()              -> True if player accepts (bad ending)
  sneak(state)           lens = True
  retreat()
  run(state=None)        -> 3, 5 or 0

chapter5.py
  install_lens(state)    lamp_lit = True, win message
  show_page(state)       needs page
  hesitate()             bad ending, menu again
  epilogue(state)        free roam: talk / task / leave
  stay_as_keeper(state)  -> True if lamp_lit
  run(state=None)        -> 0

======================================================================
9. HOW TO START THE GAME
======================================================================
Full game:
    cd harrowmere
    python game.py

One chapter only (testing):
    python chapter3.py

Fastest winning path:
  Ch1: 2 (task) -> 1 (lantern) -> 4 (climb) -> y
  Ch2: 1 (search) -> 2 (desk) -> 4 (follow map)
  Ch3: 1 (confront) -> 4 (middle cave)
  Ch4: 1 (fight)
  Ch5: 1 (install lens) -> 5 (end game)

Known limits: no save/load, single player, English only.
