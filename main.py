# VALUES
class MyDict:
    def __init__(self):
        self.data = {}

    def values(self):
        qiymatlar = []
        for key in self.data:
            qiymatlar.append(self.data[key])
        return qiymatlar

d = MyDict()
d.data = {"a": 10, "b": 20, "c": 30}

print(d.values())  
