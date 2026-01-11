class flashcard():
    def __init__ (self,word, meaning):
        self.word=word
        self.meaning=meaning

    def __str__(self):
        return "{0}:{1}".format(self.word,self.meaning)
flash=[]   
while(True):
    word=input("enter a word to your flashcard")
    meaning=input("enter the meaning of the word")
    flash.append(flashcard(word,meaning))
    option=int(input("enter 0 if you want to add another word in your flashcard,else enter 1: "))
    if option==1:
        break

for i in flash:
    print(">",i)


