# Text-Based Adventure Game
# Developed by: Spenser Fenton
# IT-140 Intro to Scripting
# Student ID: 2644740

import os
import time

def show_instructions():
    """Display game instructions and commands to the player"""
    print("\n=== HOSPITAL HORROR TEXT ADVENTURE ===")
    print("Collect all 6 items to defeat the Nightmare Ghoul and escape!")
    print("Move commands: go North, go South, go East, go West")
    print("Add to Inventory: get 'item name'")
    print("Type 'exit' to quit the game")
    print("----------------------------------------")

def show_status(current_room, inventory, rooms):
    """Display player's current status"""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")
    
    if 'item' in rooms[current_room] and rooms[current_room]['item'] not in inventory:
        print(f"You see a {rooms[current_room]['item']}")
    print("---------------------------")

def system_reboot_sequence():
    """Fun system reboot sequence for when player loses"""
    print("\n" + "="*50)
    print("SYSTEM FAILURE DETECTED")
    print("INITIATING EMERGENCY REBOOT SEQUENCE...")
    print("="*50)
    
    time.sleep(2)

    for i in range(5, 0, -1):
        print(f"Rebooting in {i}...")
        time.sleep(1)
    
    print("\nREBOOTING...")
    time.sleep(2)

    reboot_messages = [
        "Checking system integrity...",
        "Loading core modules...",
        "Initializing neural interface...",
        "Restoring consciousness protocol...",
        "Re-establishing reality connection..."
    ]
    
    for message in reboot_messages:
        print(message)
        time.sleep(1.5)
    
    print("\n" + "="*50)
    print("REBOOT COMPLETE")
    print("Welcome back to the nightmare...")
    print("="*50)
    time.sleep(3)

def main():

    rooms = {
        'Hall POS_0': {
            'North': 'Hall POS_1',
            'South': 'Hall POS_3',
            'East': 'Room 302',
            'West': 'Room 301',
            'description': 'Rooms 301 and 302 are to your West and East, respectively.'
        },
        'Room 301': {
            'East': 'Hall POS_0',
            'item': 'Fuse',
            'description': 'You are in Room 301.'
        },
        'Room 302': {
            'West': 'Hall POS_0',
            'item': 'Battery',
            'description': 'You are in Room 302.'
        },
        'Hall POS_1': {
            'North': 'Hall POS_2',
            'South': 'Hall POS_0',
            'East': 'Room 304',
            'West': 'Room 303',
            'description': 'Rooms 303 and 304 are to your West and East.'
        },
        'Room 303': {
            'East': 'Hall POS_1',
            'item': 'Note',
            'description': 'You are in Room 303.'
        },
        'Room 304': {
            'West': 'Hall POS_1',
            'item': 'Ghoul-B-Gone',
            'description': 'You are in Room 304.'
        },
        'Hall POS_2': {
            'North': 'Hall POS_3',
            'South': 'Hall POS_1',
            'East': 'Room 306',
            'West': 'Room 305',
            'description': 'Rooms 305 and 306 are to your West and East.'
        },
        'Room 305': {
            'East': 'Hall POS_2',
            'item': 'None',  
            'description': 'You are in Room 305. There is nothing to do here.'
        },
        'Room 306': {
            'West': 'Hall POS_2',
            'item': 'Energy Drink',
            'description': 'You are in Room 306.'
        },
        'Hall POS_3': {
            'North': 'POS_4',  
            'South': 'Hall POS_2',
            'East': 'Elevator',
            'West': 'Broom Closet',
            'description': 'The Exit is to your North. Broom Closet to West, Elevator to East.'
        },
        'Broom Closet': {
            'East': 'Hall POS_3',
            'item': 'Key',
            'description': 'You are in the Broom Closet.'
        },
        'Elevator': {
            'West': 'Hall POS_3',
            'description': 'You step through the elevator door...'
        },
        'POS_4': {
            'South': 'Hall POS_3',
            'description': 'You face the Nightmare Ghoul!'
        }
    }

    current_room = 'Hall POS_0'
    inventory = []
    
    print("After awaking in a deserted hospital, you wander the halls, looking for anyone.")
    print("You appear to be on the 3rd floor. Sunlight shines through cracks around the exit door.")
    print("But shadows flicker behind it, as if something is waiting...")
    print("The only way out is through. Find items to defend yourself!")
    
    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)
        
        player_input = input("Enter your move: ").strip().lower()
        
        if player_input == 'exit':
            print("Thanks for playing! Stay safe...")
            break
            
        words = player_input.split()
        
        if len(words) < 2:
            print("Invalid command! Use format: 'go [direction]' or 'get [item]'")
            continue
            
        action = words[0]
        target = ' '.join(words[1:])
   
        if action == 'go':
            direction = target.title()
            if direction in rooms[current_room]:
                if rooms[current_room][direction] == 'Elevator':
                    print("You step through the elevator door and fall to your death. GAME OVER.")
                    print("Thanks for playing the game. Hope you enjoyed it.")
                    time.sleep(2)
                    system_reboot_sequence()
                    print("\n" + "="*50)
                    print("NEW GAME STARTING...")
                    print("="*50)
                    time.sleep(2)
                    current_room = 'Hall POS_0'
                    inventory = []
                    show_instructions()
                    continue
                    
                current_room = rooms[current_room][direction]
                
                if current_room == 'POS_4':
                    if len(inventory) < 6:
                        print("You're under-equipped! The Nightmare Ghoul consumes your soul")
                        print("and tosses your withered corpse into a nearby pile of bones. GAME OVER.")
                        print("Thanks for playing the game. Hope you enjoyed it.")
                        time.sleep(2)
                        system_reboot_sequence()
                        print("\n" + "="*50)
                        print("NEW GAME STARTING...")
                        print("="*50)
                        time.sleep(2)
                        current_room = 'Hall POS_0'
                        inventory = []
                        show_instructions()
                        continue
                    else:
                        print("Congratulations! You have collected all items and defeated the Nightmare Ghoul!")
                        print("You escape the hospital into the sunlight! YOU WIN!")
                        print("Thanks for playing the game. Hope you enjoyed it.")
                        break
                        
                print(rooms[current_room]['description'])
                
            else:
                print("You can't go that way!")
                
        elif action == 'get':
            if 'item' in rooms[current_room] and rooms[current_room]['item'] not in inventory:
                item = rooms[current_room]['item']
                if item.lower() == target.lower():
                    if item == 'None':
                        print("There is nothing to take here.")
                    else:
                        inventory.append(item)
                        print(f"{item} added to your inventory!")
                        del rooms[current_room]['item']
                else:
                    print(f"Can't find {target} here.")
            else:
                print("There's nothing to take here.")
                
        else:
            print("Invalid command! Use 'go [direction]' or 'get [item]'")

if __name__ == "__main__":
    main()