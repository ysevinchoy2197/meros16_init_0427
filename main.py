#17-misol
class Bank:
    def __init__(self, nomi):
        self.nomi = nomi

    def xizmat(self):
        print("Xizmat ko‘rsatmoqda")

class OnlaynBank(Bank):

    def xizmat(self):
        super().xizmat()
        print("Onlayn xizmat")

b1 = Bank("Xizmat ko‘rsatmoqda")
b1.xizmat()

o1 = OnlaynBank("Onlayn xizmat")
o1.xizmat()
