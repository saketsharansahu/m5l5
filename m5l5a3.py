class india:
    def capital(self):
        print("the capital of india is new delhi")

    def language(self):
        print("the most widely spoken language in india is hindi")

    def type(self):
        print("india is a devloping country")

class USA:
    def capital(self):
        print("the capital of USA is washington DC")

    def language(self):
        print("the widely spoken language in USA is english")

    def type(self):
        print("USA is a devloped country")

obj1 = india()
obj2 = USA()

for i in (obj1,obj2):
    i.capital()
    i.language()
    i.type()

        