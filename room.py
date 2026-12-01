class Room:
    reverse = {"North":"South", "East":"West", "South":"North", "West":"East"}
    def __init__(self, name):
        self.description = None
        self.name = name
        self.linked_rooms = {}
        self.entities = []
        
    def get_description(self):
        return self.description
    
    def set_description(self, desc):
        self.description = desc

    def link_room(self, room_to, direction):
        self.linked_rooms[direction] = room_to
        room_to.linked_rooms[Room.reverse[direction]] = self
        
    def get_details(self):
        print("\n")
        print(self.name)
        print(f" - {self.get_description()}")
        print("-"*50)
        for i in self.linked_rooms:
            print(f"{self.linked_rooms[i].name} is to the {i}")
        
        for e in self.entities:
            if e.name != "You":
                print(f"{e.title} {e.name} is in the {self.name}")
            
    def check_direction(self, direction):
        if direction in self.linked_rooms:
            return True
        else:
            return False