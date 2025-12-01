name = input("What is your name? ")
print("Welcome", name, "to this adventure")

print("You walk alone on a cold winter night... ")
print("surely you'll freeze out here. In front of you is an abandoned hospital")
print("it gives you the creeps but when it's this cold...")
print("you could also sleep in the dumpster in front of it.")


answer = input("What do you choose. (hospital/dumpster) ")

if answer == "hospital":
    print("You choose a hospital")
    print("Good choice, i'm sure it's warm and peaceful in there.")

elif answer == "dumpster":
    print("You choose a dumpster")
    print("Due to the extreme cold and no insulation inside the dumpster")
    print("You have died.")

else:
    print("Not a valid option!")
