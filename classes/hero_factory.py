class Superhero:
    def __init__(self, name,appearance, strength, speed, flyable):
        self.name = name
        self.appearance = appearance
        self.strength = strength
        self.speed = speed
        self.flyable = flyable  
     
    def perform_ability(self):
        return f"""{self.name} has:
        strength/s - {self.strength},  
        speed - {self.speed}, 
        flyable - {self.flyable}"""
    
    def get_appearance(self):
        return f"{self.name} appearance - {self.appearance}"
    
class LionMan(Superhero):
    def perform_ability(self):
        return f"{self.name} uses his power to reach his destination in no time"
    
class MonkeyMan(Superhero):
    def perform_ability(self):
        return f"{self.name} is very strong can lift the mountain with one hand and uses his flying ability to travel the world "


    
lion_man = LionMan("Narasimha","half lion and half human","['Vanish','strong']","fraction of second to destination", False)
print(lion_man.name)
print(lion_man.get_appearance())
print(lion_man.perform_ability())

monkey_man = MonkeyMan("Vaanar","monkey","['Flying','strong']","100", True)
print(monkey_man.name)
print(monkey_man.get_appearance())
print(monkey_man.perform_ability())


    

 

    
   
   


  
