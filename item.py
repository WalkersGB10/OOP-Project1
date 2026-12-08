class Item:
    def __init__(self):
        self.name = ""
        self.description = ""
        self.location = None
        
    def get_name(self):
        return self.name
    
    def set_name(self,name):
        self.name = name
        
    def get_description(self):
        return self.description
    
    def set_description(self,desc):
        self.description = desc
    
    def set_location(self, dest):
        if self.location != None:
            self.location.items.remove(self)
        self.location = dest
        self.location.items.append(self)


