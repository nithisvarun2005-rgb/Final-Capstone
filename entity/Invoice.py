class Invoice:

    def __init__(self, invoiceID, sessionID, amount,
                 invoiceDate, paymentStatus):

        self.__invoiceID = invoiceID
        self.__sessionID = sessionID
        self.__amount = amount
        self.__invoiceDate = invoiceDate
        self.__paymentStatus = paymentStatus

    def getInvoiceID(self):
        return self.__invoiceID

    def setInvoiceID(self, invoiceID):
        self.__invoiceID = invoiceID

    def getSessionID(self):
        return self.__sessionID

    def setSessionID(self, sessionID):
        self.__sessionID = sessionID

    def getAmount(self):
        return self.__amount

    def setAmount(self, amount):
        self.__amount = amount

    def getInvoiceDate(self):
        return self.__invoiceDate

    def setInvoiceDate(self, invoiceDate):
        self.__invoiceDate = invoiceDate

    def getPaymentStatus(self):
        return self.__paymentStatus

    def setPaymentStatus(self, paymentStatus):
        self.__paymentStatus = paymentStatus