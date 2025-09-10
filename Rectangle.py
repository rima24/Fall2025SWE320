class Rectangle:
    """This class describes a rectangle"""
    #constructor: attributes
    def __init__(self):
        self.length=0.0
        self.breadth=0.0
    #functions
    def getlength(self):
        return self.length
    def getbreadth(self):
        return self.breadth
    def setlength(self,newlength):
        self.length=newlength
    def setbreadth(self,newbreadth):
        self.breadth=newbreadth
    def areaRectangle(self):
        area=self.length*self.breadth
        return area

#create the objects
RedRectangle=Rectangle()
RedRectangle.setlength(20)
RedRectangle.setbreadth(25.2)
print("The area of the RedRectangle is ",RedRectangle.areaRectangle())
BlueRectangle=Rectangle()
BlueRectangle.setlength(12.5)
BlueRectangle.setbreadth(15.5)
print("The area of the BlueRectangle is", BlueRectangle.areaRectangle())
print("The length of the blue rectangle is:",BlueRectangle.getlength())
print("The breadth of the blue rectangle is:",BlueRectangle.getbreadth())
