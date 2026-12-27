from random import randint

class train:
    def __init__(self, trainno):
        self.trainno=trainno
    def book(self,fro,to):
        print(f"the train no:{self.trainno} is going from {fro} to {to}")
    def getfare(self):
        print(f'The train no:{self.trainno} costs {randint(2500,10000)}')
    def getstatus(self):
        print(f"the train no:{self.trainno} is running on time")
t=train(12345)
t.book('karachi','hyderabad')
t.getfare()
t.getstatus()
        