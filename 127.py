class see():

    def __init__(self,x):
        self.x=x
    def __lt__(self,other):
    
        if (self.x < other.x):
            return ("o1 is less than o2")
        else:
            return ("o2 is less than o1")

    def __eq__(self, other):
        if self.x==other.x:
            return ("o1 and o2 are equal")
        else:
            return ("o1 and o2 are not equal")

o1=see(2)
o2=see(7)
print(o1<o2)
print(o1==o2)
    

