# Write code below 💖


import random

def choose_option(question):
    print("\n" + question)
    print("1. Yes")
    print("2. No")

    choice = input("Enter your choice (1 or 2): ")

    while choice != "1" and choice != "2":
        print("Invalid choice! Try again.")
        choice = input("Enter your choice (1 or 2): ")

    return choice


print("==============================")
print("     ZOMBIE SURVIVAL 🧟")
print("==============================")

name = input("Enter your name: ")

health = 100
supplies = 0

print("\nWelcome", name)
print("You are trapped in a city full of zombies!")
print("Your mission is to survive.")

choice = choose_option("You see an abandoned house. Do you enter?")

if choice == "1":
    print("\nYou entered the house .")
    supplies = supplies + 1
    print ("You found some food!")
    choice = choose_option("You hear a zombie outside . do you fight")
    if choice =="1":
      power = random.randint(1,10)

      if power >=5:

        print("\nYou defeated the zombie!")
        print("You found a safe place.")
        health = health -20
      else:
        print ("\n The zombie attacked you!")
        health = health -60

    else:
      print ("\nYou escaped quietly.")
      health = health -10
else :
  print("\nyou stayed outside.")
  print("A zombie suddely appeared!")
  choice = choose_option("Do you run away?")
  if choice == "1":
    print("\nYou escaped successfully!")
    supplies = supplies+1
  else:
    print("\nThe zombie attacked you!")
    health = health -50



print ("\n==========FINAL REASULT==========")
print("Player:",name)
print("Health:",health)
print("Supplies:", supplies)
if health <=0:
  print("GAME OVER! You did not survive.")
elif health >=70:
  print("congratulations! you survived!")
else :
  print("You survived, but you are badly injured!")

print("=============END OF GAME==========")