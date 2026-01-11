import random
class fruitquiz():
    def __init__(self):
        self.fruit={"apple":"red","orange":"orange","watermelon":"green","banana":"yellow"}
    def quiz(self):
        while(True):
            fruit,colour=random.choice(list(self.fruit.items()))
            print("what is the color of ",fruit)
            qs=input()
            if qs.lower()==colour:
                print("correct answer")
            else:
                print("incorrect answer")
            option=int(input("enter 0 if you want to add another word in your flashcard,else enter 1: "))
            if option==1:
                break

f=fruitquiz()
f.quiz()


            