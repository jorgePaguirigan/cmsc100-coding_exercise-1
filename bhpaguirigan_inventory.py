
slots_with_items = input()
inventory = {}

for i in range(int(slots_with_items)):
    text = input()
    name_and_amount = text.split( )
    if name_and_amount[0] in inventory.keys():
        inventory.update({name_and_amount[0]: int(name_and_amount[1]) + inventory[name_and_amount[0]]})
        #print(inventory)
        # = int(name_and_amount[1])
        # thisdict.update({"year": 2020}) 
    else:
        inventory[name_and_amount[0]] = int(name_and_amount[1])

for x, y in inventory.items():
  print(x, end=" ")
  if y <= 64:
      print(1)
      #print(y)
  elif y%64 == 0:
      print(int(y/64))
  else:
      print(int(y//64+1))
    

