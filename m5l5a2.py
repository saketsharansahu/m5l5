from abc import ABC

class animal(ABC):

    def move(self):
        pass

class human(animal):

    def move(self):
        print("i can walk and run in two legs")

class snake(animal):

    def move(self):
        print("i can crawl")

class lion(animal):

    def move(self):
        print("i can run walk in four legs")

class bird(animal):

    def move(self):
        print("i can fly")

obj1 = human()
obj1.move()

obj2 = snake()
obj2.move()

obj3 = lion()
obj3.move()

obj4 = bird()
obj4.move()