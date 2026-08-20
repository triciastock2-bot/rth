class Computer:

    def __init__(self):
        self.__maxprice = 980

    def sell(self):
        print("Selling Price: {}",format(self.__maxprice))

    def setMaxPrice(self, price):
        self.__maxprice = price

c = Computer()
c.sell()

c.__maxprice = 1000000
c.sell()

c.setMaxPrice(10000000)
c.sell()