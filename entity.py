from random import randint
class Entity:
    def __init__(self, title, name, location):
        self.title = title
        self.name = name
        self.location = location
        self.description = ""
        self.dialogue = None
        location.entities.append(self)
    
    def move(self, direction):
        if self.location.check_direction(direction):
            self.exit(self.location)
            self.location.entities.remove(self)
            self.location = self.location.linked_rooms[direction]
            self.location.entities.append(self)            
            self.enter(self.location)
        else:
            if self.name == "You":
                print(f"Could not move {direction}")
        
    def enter(self, room):
        if self.name == "You":
            print(f"{self.name} entered {self.location.name}")
            #room.get_details()
        else:
            for i in room.entities:
                if i.name == "You":
                    print(f"{self.title} {self.name} entered {self.location.name}")
                
    def exit(self, room):
        if self.name != "You":
            for i in room.entities:
                if i.name == "You":
                    print(f"{self.title} {self.name} exited {self.location.name}")
    
    def set_description(self, desc):
        self.description = desc
    
    def get_description(self):
        return self.description
    
    def set_dialogue(self, quote):
        self.dialogue = [quote]
    
    def add_dialogue(self, quote):
        self.dialogue.append(quote)
    
    def converse(self):
        if self.dialogue != None:
            if len(self.dialogue) != 0:
                print(self.dialogue[randint(0, len(self.dialogue)-1)])
    
class Player(Entity):
    def __init__(self, title, name, location):
        super().__init__(title, name, location)
    
    def pl_move(self):
        direction = input("Which direction would you like to go?").title()
        self.move(direction)
    
    def inspect(self):
        if len(self.location.items) == 0:
            print(f"There are no items to inspect in {self.location.name}")
        else:
            item = input("What would you like to inspect?").title()
            for i in self.location.items:
                if item == i.name:
                    print(f"{i.name} - {i.get_description()}")
    
    def talk(self):
        if len(self.location.entities) <= 1:
            print("There is nobody around to listen")
        else:
            name = input("Who would you like to talk to?").title()
            for e in self.location.entities:
                if e.title != None:
                    if e.title in name and e.name in name:
                        e.converse()

