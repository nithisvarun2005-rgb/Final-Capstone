class Driver:

    def __init__(self, driverID, driverName, email, phone, walletBalance):
        self.__driverID = driverID
        self.__driverName = driverName
        self.__email = email
        self.__phone = phone
        self.__walletBalance = walletBalance

    def getDriverID(self):
        return self.__driverID

    def setDriverID(self, driverID):
        self.__driverID = driverID

    def getDriverName(self):
        return self.__driverName

    def setDriverName(self, driverName):
        self.__driverName = driverName

    def getEmail(self):
        return self.__email

    def setEmail(self, email):
        self.__email = email

    def getPhone(self):
        return self.__phone

    def setPhone(self, phone):
        self.__phone = phone

    def getWalletBalance(self):
        return self.__walletBalance

    def setWalletBalance(self, walletBalance):
        self.__walletBalance = walletBalance