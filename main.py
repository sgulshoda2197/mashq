
# 1-m
class Inson:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def malumot(self):
        print(f"Ism: {self.ism}")
        print(f"Yosh: {self.yosh}")


class Talaba(Inson):
    def __init__(self, ism, yosh, universitet):
        super().__init__(ism, yosh)
        self.universitet = universitet

    def malumot(self):
        super().malumot()
        print(f"Universitet: {self.universitet}")



t = Talaba("Ali", 20, "TATU")
t.malumot()


# 2-m
class Hayvon:
    def __init__(self, nomi):
        self.nomi = nomi

    def ovoz(self):
        print("Noma'lum ovoz")


class It(Hayvon):
    def __init__(self, nomi, zoti):
        super().__init__(nomi)
        self.zoti = zoti

    def ovoz(self):
        print(f"Nomi: {self.nomi}")
        print(f"Zoti: {self.zoti}")
        print("Vov-vov")



i = It("Rex", "Ovchi it")
i.ovoz()

3-m

class Transport:
    def __init__(self, nomi, tezlik):
        self.nomi = nomi
        self.tezlik = tezlik

    def info(self):
        print(f"Nomi: {self.nomi}")
        print(f"Tezlik: {self.tezlik}")


class Mashina(Transport):
    def __init__(self, nomi, tezlik, yoqilgi):
        super().__init__(nomi, tezlik)
        self.yoqilgi = yoqilgi

    def info(self):
        super().info()
        print(f"Yoqilgi: {self.yoqilgi}")



m = Mashina("Cobalt", 180, "benzin")
m.info()


# 4-m
class Xodim:
    def __init__(self,ism,maosh):
        self.ism = ism
        self.maosh = maosh

    def info(self):
        print(f'ism:{self.ism}')
        print(f'maosh:{self.maosh}')

class Dasturchi(Xodim):
    def __init__(self, ism, maosh, til):
        super().__init__(ism,maosh)
        self.til = til

    def info(self):
        super().info()
        print(f'til:{self.til}')

x = Xodim('ali','5000')
x.info()
