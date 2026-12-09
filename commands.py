def get_input(player):
  full_command = input("action: ")
  full_command = command.split()
  command = full_command[0]
  action = full_command[1]
  if command == "move" or comand == "Move" or command == "m" or command == "M":
    if action == "North" or action == "north":
      valid = True
      move(player, north)
      return valid
    elif action == "South" or action == "south":
      valid = True
      move(player, south)
      return valid
    elif action == "East" or action == "east":
      valid = True
      move(player, east)
      return valid
    elif action == "West" or action == "west":
      valid = True
      move(player, west)
      return valid
    else:
      valid = False
      return valid
  elif command == "look" or command == "Look" or command == "l" or command == "L":
    valid = True
    look(player)
    return valid
  elif command == "inventory" or command == "Inventory" or command == "i" or command == "I":
    valid = True
    for i in range(len(player.inventory)):
      print(player.inventory[i].name)
    return valid
  
