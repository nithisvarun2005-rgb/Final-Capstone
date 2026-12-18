class Vehicle:

    def __init__(self, vehicleID, driverID, registrationNumber, brand, model):
        self.__vehicleID = vehicleID
        self.__driverID = driverID
        self.__registrationNumber = registrationNumber
        self.__brand = brand
        self.__model = model

    def getVehicleID(self):
        return self.__vehicleID

    def setVehicleID(self, vehicleID):
        self.__vehicleID = vehicleID

    def getDriverID(self):
        return self.__driverID

    def setDriverID(self, driverID):
        self.__driverID = driverID

    def getRegistrationNumber(self):
        return self.__registrationNumber

    def setRegistrationNumber(self, registrationNumber):
        self.__registrationNumber = registrationNumber

    def getBrand(self):
        return self.__brand

    def setBrand(self, brand):
        self.__brand = brand

    def getModel(self):
        return self.__model

    def setModel(self, model):
        self.__model = model