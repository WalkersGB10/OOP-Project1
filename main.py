from room import Room
from entity import *
from item import Item
from random import randint
from time import sleep

directions = ["North", "East", "South", "West"]

def npc_do_something(npc):
    n = randint(0,1)
    if n == 0:
        return
    direction = directions[randint(0,3)]
    npc.move(direction)

kitchen = Room("Kitchen")
bathroom = Room("Bathroom")
dining = Room("Dining Room")
bedroom = Room("Bedroom")
living = Room("Living Room")

kitchen.set_description("A degraded room filled with flies")
bathroom.set_description("A room with off-white tiling and a collapsed bathtub")
dining.set_description("A room with a long table set for 6")
bedroom.set_description("A room with a king sized bed left unmade")
living.set_description("A large room populated by one L-sofa")

kitchen.link_room(living, "North")
bathroom.link_room(bedroom, "West")
dining.link_room(kitchen, "North")
dining.link_room(bathroom, "West")
dining.link_room(living, "South")
dining.link_room(bedroom, "East")

player = Player(None, "You", dining)

npcs = []

arthur = Entity("Mr", "Birling", bedroom)
arthur.set_dialogue("The Titanic... unsinkable absolutely unsinkable")
arthur.add_dialogue("It is my duty to keep labour costs down")
arthur.add_dialogue("The Germans don't want war; nobody wants war; only some half-civilised folk in the Balkans")
npcs.append(arthur)

sybil = Entity("Mrs", "Birling", kitchen)
sybil.set_dialogue("I did my duty.")
sybil.add_dialogue("So I used my influence to have it refused")
sybil.add_dialogue("Girls of that class...")
npcs.append(sybil)

gerald = Entity("Gerald", "Croft", bathroom)
gerald.set_dialogue("Now what about this ring Sheila")
gerald.add_dialogue("She was pretty and a good sport")
gerald.add_dialogue("I didn't feel about her as she felt about me")
npcs.append(gerald)

eric = Entity("Eric", "Birling", living)
eric.set_dialogue("Why shouldn't they try for higher wages?")
eric.add_dialogue("I threatened to make a row")
eric.add_dialogue("You're not the kind of father a chap could go to when he's in trouble")
npcs.append(eric)

sheila = Entity("Sheila","Birling", dining)
sheila.set_dialogue("I told himthat if he didn't fire that girl I'd get mother to close our account with them")
sheila.add_dialogue("The way you goes talk, it scaresme. You began to learn something but now you've stopped")
sheila.add_dialogue("These girls aren't just cheap labour, they're people")
npcs.append(sheila)

coin = Item()
coin.set_name("Doubloon")
coin.set_description("A golden coin worth £50")
coin.set_location(bedroom)

#player.location.get_details()
while True:
    player.location.get_details()
    sleep(2.5)
    ans = input("\nWhat would you like to do?\n1. Move\n2. Inspect Items\n3. Talk")
    sleep(2.5)
    if ans == "1":
        change = player.pl_move()
    elif ans == "2":
        player.inspect()
    elif ans == "3":
        player.talk()
    else:
        print("You look confused...")
        
    for npc in npcs:
        change = npc_do_something(npc)
    sleep(2.5)
