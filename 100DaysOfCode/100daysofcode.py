#Day1
#print("""
#Elias
#24th November 2026
#I am signing up for Replit's 100 days of python challenge!
#I will make sure to spend some time every day coding along, for a minimum of 10 minutes a day.
#I'll (not) be using Replit, an amazing online IDE so I can do this from my phone wherever I happen to be.
#No excuses for not coding from the middle of a field!
#I am feeling 🐧
#You (can't) follow my progress at replit.com/@IsTheMoonBig
#""")

#Day2
#print("Getting to know you!")
#name = input("What's your name?: ")
#food = input("What's your favourite food?: ")
#music = input("What's your favourite music?: ")
#habitat = input("Where do you live?: ")
#moon = input("Is the moon big?: ")

#print(f"""
#You are
#{name}
#You're probably hungry for
#{food}
#And you're definitely getting your groove on to
#{music}
#living in the amazing
#{habitat}
#and of course the moon is big!
#""")


#Day3
#food = input("Name a food: ")
#plant = input("Name a type of plant: ")
#cook = input("Name a method of cooking: ")
#burn = input("Name a way of describing burnt food: ")
#DIY = input("Name a DIY item: ")

#print("IsTheMoonBig Cafe")
#print("MENU")
#print(f"{cook} {food} with {burn} {plant} on a bed of {DIY}")

#Day4
#print("===Your Adventure Simulator===")
#print("You will be asked some questions, then a story will be created about you!")
#name = input("What is your name?: ")
#enemy = input("Who is your enemy?: ")
#superpower = input("If you had a superpower, what would it be?: ")
#print(f"""
#Chapter 1
#It was a dark and stormy night, and {name} was stroling casually through the creepy, haunted castle grounds.
#Suddenly, {name}'s arch-enemy {enemy} appeared!
#However, {name} wasn't worried, as they had the power of {superpower} by their side!""")
#attack = input("Name a type of attack, like a kick: ")
#defend = input("Name a way to defend: ")
#power = input("Name a way you could use your power to attack someone: ")
#print(f"""
#Chapter 2
#Quickly, {enemy} charged at {name}, before trying to attack them with a {attack}
#Luckily, {name} saw it coming, and defended with a {defend}
#Then, {name} quickly used their power to {power}, hitting {enemy} and knocking him out!""")
#friend = input("what is the name of your best friend?: ")
#reward = input("what is your favourite thing?: ")
#print(f"""
#Chapter 3
#with {enemy} defeated, {name} was greeted as a hero
#their best friend {friend}, crowned them monarch of the world
#and {name} was given as many {reward}s as they could want
#ps the moon is big""")

#Day5
#print("--Hermitcraft Character Quiz--")
#print("Which member are you?")
#q1 = input("Are you a builder? y/n ")
#if q1 == "y":
    #print("Good for you!")
    #q2 = input("Do you have an insatiable hunger for fire and chaos? y/n ")
    #if q2 == "y":
        #print("Ah, I like you")
        #q3 = input("Finally, do you prefer wheels or sweaters? no caps ")
        #if q3 == "sweaters":
            #print("You're Grian!")
        #else:
            #print("You're Scar!")
    #else:
        #print("Boring, but ok")
        #q3 = input("Finally, are you upside down? y/n ")
        #if q3 == "y":
            #print("You're Pearl!")
        #else:
            #print("You're Gem!")


#else:
    #print("That's alright, building is very hard!")
    #q2 = input("Are you good at redstone? y/n ")
    #if q2 == "y":
        #print("Good for you, redstone is complicated!")
        #q3 = input("Are you a bit of a builder as well? y/n ")
        #if q3 == "y":
            #print("Wow, multitalented")
            #q4 = input("Finally, do you prefer minigames or doors? no caps ")
            #if q4 == "doors":
                #print("You're Mumbo!")
            #else:
                #print("You're Tango!")
        #else:
            #print("That's okay, you don't have to be good at everything!")
            #q4 = input("Finally, are you part of EGG? y/n ")
            #if q4 == "y":
                #print("You're Etho!")
            #else:
                #print("You're Impulse!")

    #else:
        #print("That's fine, redstone is complicated")

        #q3 = input("Are you a bit of a jokester? y/n ")
        #if q3 == "y":
            #print("You're Skizz!")
        #else:
            #print("Then I have no idea who you are! but the moon is big!")


#Day6
print("LOGIN SYSTEM")
print("++++++++++++++++++++")
username = input("What is your username? :")
password = input("What is your password? :")

if username == "Elias" and password == "BiggestBird123":
    print("Good morrow sire bird")
    print("The moon is looking big today")
    print("Please come in")
elif username == "Idris" and password == "uhuhuhuh123":
    print("Well hello there big 'dris")
    print("Please come in")
elif username == "Jaden" and password == "ILikePuppies123":
    print("Welcome Jaden, to the land of computers")
    print("Please come in")
else:
    print("Invalid user")