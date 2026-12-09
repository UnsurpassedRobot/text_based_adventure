def get_input(player, room, map):
  full_command = input("action: ")
  full_command = command.split()
  command = full_command[0]
  action = full_command[1]
  if command == "move" or comand == "Move" or command == "m" or command == "M":
    if action == "North" or action == "north":
      valid = True
      move(player, map, north)
      return valid
    elif action == "South" or action == "south":
      valid = True
      move(player, map, south)
      return valid
    elif action == "East" or action == "east":
      valid = True
      move(player, map, east)
      return valid
    elif action == "West" or action == "west":
      valid = True
      move(player, map, west)
      return valid
    else:
      valid = False
      return valid
  elif command == "look" or command == "Look" or command == "l" or command == "L":
    valid = True
    look(room)
    return valid
  elif command == "inventory" or command == "Inventory" or command == "i" or command == "I":
    valid = True
    print("inventory:")
    for i in range(len(player.inventory)):
      print(player.inventory[i].name)
    return valid

def look(room):
  if room.darkness == True:
    print("It is too dark to see")
  else:
    print(room.look)
    print("items present:")
    visible_items = []
    for i in range(len(room.items)):
      if room.items[i].hidden == False:
        visible_items.append(room.items[i])
    print(visible_items)

