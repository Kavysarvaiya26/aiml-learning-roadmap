# Encapsulation 


class student:

    def __init__(self,name ,roll):

        # self.name = name
        # self.roll = roll        #publick attribute
        
        # self._name = name
        # self._roll = roll       #private attribute
        
        self.__name = name
        self.__roll = roll        #protected attribute

   # getter method
    def show_value(self):
        print(self.__name)
        print(self.__roll)
    
    # setter method
    def change_value(self,new_roll):
        self.__roll = new_roll
        print(self.__roll)

std2 = student("kavyh",90)

std2.show_value()
std2.change_value(91)
