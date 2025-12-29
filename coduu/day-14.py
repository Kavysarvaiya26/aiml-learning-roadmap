class shape:

    def shape(self):    
        self.shape = shape

class circle(shape):
    def __init__(self, radiaus):
        self.radiaus = radiaus
    def area(self): 
        return 3.14 * self.radiaus ** 2
    
class squere(shape):
    def __init__(self, width):
        self.width = width
    def area(self):
        return self.width ** 2
        
class triange(shape):
    def __init__(self,widht,heaught):
        self.width=widht
        self.heaught=heaught
    def area(self):
        return self.width * self.heaught * 0.5
    
shape = [circle(4),squere(4),triange(2,5)]

for shape in shape:
    print(f"{shape.area()}")
