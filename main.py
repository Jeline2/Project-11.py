class Polygon:
    def __init__(self,Shape,formula):
        self.Shape=Shape
        self.formula=formula
    def printname(self):
        print(self.Shape,self.formula)
class Triangle(Polygon):
    def __init__(self,Shape,Area):
        super().__init__(Shape,Area)
        self.Area_of_triangle_is= Area
x=Triangle("Triangle","1/2BH")
x.printname()
print(x.Area_of_triangle_is)