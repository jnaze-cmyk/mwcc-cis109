class Character:
    def __init__(self, name, strength, dexterity, hit):
        self.state = {
            "name": ()
            "strength": 0,
            "decterity": 0,
            "hit_points": hit_points,
            "armor_class": armor_class
            "inventory": []
        }
        

    

#if - use accesor not mutator. if + use both

#accesor
    @property
    def name(self):
        return self.__state["name"]
#mutator
    @name.setter
    def name(self, value):
        self.__state["name"]