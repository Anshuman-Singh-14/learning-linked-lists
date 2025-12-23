

class car:
    # init acts as a constructor for the values passed into the class
    def __init__(self, brand, modelName, color, engineType, turbo, build):
        self.brand = brand
        self.model = modelName
        self.color = color
        self.engine = engineType
        self.turbo = turbo
        self.build = build

    def printSetup(self):
        # self is passed to allow the object attributes to be accessed by the function
        print("Car :", self.brand, self.model)
        print("color :", self.color)
        print("engine type :", self.engine)
        print("Turbo :", self.turbo)
        print("build type :", self.build)

    def compareEngine(self, car):

        if self.engine == car.engine:
            return True
        elif self.engine != car.engine:
            return False



#another way to write the below class instance is : 
# c3 = car("Lamborghini", "Aventador", "Canary yellow", "V6", "twin turbo", "track")
#
c1 = car("Mazda", "RX-7", "veilside orange/black (hanlue edition)", "V8", "Screw Supercharger", "drift")
c2 = car("Lamborghini", "Aventador", "Canary yellow", "V6", "twin turbo", "track")


print(c1.printSetup())
print(c2.printSetup())

if c1.compareEngine(c2):
    print(c1.brand, c1.model, "has the same engine as", c2.brand, c2.model)
else:
    print(c1.brand, c1.model, "does not have the same engine as", c2.brand, c2.model)