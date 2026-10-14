# Hospital Horror: A Text-Based Adventure

A small command-line adventure game written in Python for **IT-140: Introduction to Scripting** at Southern New Hampshire University (SNHU).

You wake up in a deserted hospital with sunlight leaking around the exit door and something waiting behind it. Explore the 3rd floor, collect six items, and face the Nightmare Ghoul. Show up under-equipped, or take the wrong door, and the game ends.

## Running the game

Requires Python 3.6 or newer. There are no third-party dependencies.

```bash
python3 TextBasedGame.py
```

## How to play

| Command | Action |
|---|---|
| `go North` / `South` / `East` / `West` | Move between rooms (case-insensitive) |
| `get <item name>` | Pick up the item in the room, e.g. `get fuse` |
| `exit` | Quit the game |

Your current room, inventory, and any visible item are shown before every move.

## The goal

Collect **all 6 items** before confronting the Nightmare Ghoul at the exit.

- **Win:** reach the exit with all 6 items in your inventory.
- **Lose:** reach the exit with fewer than 6 items, or step into the elevator shaft.

After a loss, the game plays a short "system reboot" sequence and starts a new game.

## Map

```
                  [ EXIT: Nightmare Ghoul ]
                             |
 [ Broom Closet ] ---- [ Hall POS_3 ] ---- [ Elevator ]
                             |
 [ Room 305 ]  ------- [ Hall POS_2 ] ---- [ Room 306 ]
                             |
 [ Room 303 ]  ------- [ Hall POS_1 ] ---- [ Room 304 ]
                             |
 [ Room 301 ]  ------- [ Hall POS_0 ] ---- [ Room 302 ]
                           START
```

<details>
<summary>Spoilers: item locations</summary>

| Room | Item |
|---|---|
| Room 301 | Fuse |
| Room 302 | Battery |
| Room 303 | Note |
| Room 304 | Ghoul-B-Gone |
| Room 306 | Energy Drink |
| Broom Closet | Key |

Room 305 is empty, and the elevator is a death trap.

</details>

## How it works

- The map is a dictionary of rooms, each mapping directions to neighboring rooms, plus an optional `item` and a `description`.
- The main loop shows status, reads a `verb noun` command, and updates the player's room and inventory.
- Win and lose conditions are checked when the player moves into the exit room (`POS_4`) or the elevator.

## Author

Spenser Fenton ([@rotarybean](https://github.com/rotarybean))
