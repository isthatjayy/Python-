class Mycar:
    def Mycar(self):
        print("This is my car")

class othercar(Mycar):

    def othercar(self):
        print("this is other car")
        
    def Mycar(self):
        print("This is my car")

    def mycar(self):
        super().Mycar()

myobj = othercar()
myobj.Mycar()

