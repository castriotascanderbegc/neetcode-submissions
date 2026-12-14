""" 
    Design Pattern: The Adapter Pattern

    Below shows an example of the usage of the Adapter Pattern
"""
class Square:
    def __init__(self, sideLength=0.0):
        self.sideLength = sideLength

    def getSideLength(self) -> float:
        return self.sideLength
    
class SquareHole:
    def __init__(self, sideLength: float):
        self.sideLength = sideLength

    def canFit(self, square: Square):
        return self.sideLength >= square.getSideLength()

class Circle:
    def __init__(self, radius: float):
        self.radius = radius

    def getRadius(self):
        return self.radius

class CircleToSquareAdapter(Square):
    def __init__(self, circle: Circle):
      # Write your code here
      self.diameter = 2 * circle.getRadius()
    
    def getSideLength(self) -> float:
      # Write your code here
      return self.diameter
    