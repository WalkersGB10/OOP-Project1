class Entity:
    def __init__(self, title, name, location):
        self.title = title
        self.name = name
        self.location = location
        location.entities.append(self)
    
    def move(self, direction):
        if self.location.check_direction(direction):
            self.location.entities.remove(self)
            self.location = self.location.linked_rooms[direction]
            self.enter(self.location)
        
    def enter(self, room):
        if self.name == "You":
            print(f"{self.name} entered {self.location.name}")
            room.get_details()
        else:
            if player in room.entities:
                print(f"{self.title} {self.name} entered {self.location.name}")