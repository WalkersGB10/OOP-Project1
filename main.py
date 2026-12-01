from room import Room
from entity import Entity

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

'''kitchen.get_details()
bathroom.get_details()
dining.get_details()
bedroom.get_details()
living.get_details()'''

player = Entity("Dr", "You", dining)
player.move("East")
