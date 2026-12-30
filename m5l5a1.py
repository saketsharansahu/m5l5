from abc import ABC, abstractmethod

class parent(ABC):

    def print(self,x):
        self.x = x
        print("i am printing,",self.x)

    @abstractmethod

    def task(self):
        print("i am a abstract method")
    

class kid(parent):

    def task(self):
        print("i am a overriden method")

obj = kid()
obj.task()
obj.print(100)

    