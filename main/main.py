
from datetime import datetime
from decimal import Decimal, InvalidOperation

from dao.StationDAO import StationDAO
from dao.ChargerDAO import ChargerDAO
from dao.ConnectorTypeDAO import ConnectorTypeDAO
from dao.DriverDAO import DriverDAO
from dao.VehicleDAO import VehicleDAO
from dao.ReservationDAO import ReservationDAO
from dao.ChargingSessionDAO import ChargingSessionDAO
from dao.InvoiceDAO import InvoiceDAO

from entity.Station import Station
from entity.Charger import Charger
from entity.ConnectorType import ConnectorType
from entity.Driver import Driver
from entity.Vehicle import Vehicle
from entity.Reservation import Reservation
from entity.ChargingSession import ChargingSession
from entity.Invoice import Invoice


class MainModule:

    def __init__(self):
        self.stationDAO = StationDAO()
        self.chargerDAO = ChargerDAO()
        self.connectorTypeDAO = ConnectorTypeDAO()
        self.driverDAO = DriverDAO()
        self.vehicleDAO = VehicleDAO()
        self.reservationDAO = ReservationDAO()
        self.chargingSessionDAO = ChargingSessionDAO()
        self.invoiceDAO = InvoiceDAO()

    # ================= DISPLAY FORMATTING =================

    def displayRecords(self, title, records, labels):

        if not records:
            print("No records found!")
            return

        print("\n========== " + title + " ==========")

        for record in records:
            print("\n----------------------------------------")

            for index, value in enumerate(record):
                if isinstance(value, Decimal):
                    value = f"{value:.2f}"

                label = labels[index] if index < len(labels) else f"Column {index + 1}"
                print(f"{label:<25}: {value}")

        print("----------------------------------------")

    def displayRecord(self, title, record, labels):

        if record:
            self.displayRecords(title, [record], labels)
        else:
            print("Record not found!")

    # ================= MAIN MENU =================

    def mainMenu(self):

        while True:
            print("\n===== SMART EV CHARGING NETWORK MANAGER =====")
            print("1. Station Management")
            print("2. Charger Management")
            print("3. Connector Type Management")
            print("4. Driver Management")
            print("5. Vehicle Management")
            print("6. Reservation Management")
            print("7. Charging Session Management")
            print("8. Invoice Management")
            print("0. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.stationMenu()
            elif choice == "2":
                self.chargerMenu()
            elif choice == "3":
                self.connectorTypeMenu()
            elif choice == "4":
                self.driverMenu()
            elif choice == "5":
                self.vehicleMenu()
            elif choice == "6":
                self.reservationMenu()
            elif choice == "7":
                self.chargingSessionMenu()
            elif choice == "8":
                self.invoiceMenu()
            elif choice == "0":
                print("Thank you for using Smart EV Charging Network Manager!")
                break
            else:
                print("Invalid choice! Please try again.")

    # ================= STATION MANAGEMENT =================

    def stationMenu(self):

        while True:
            print("\n===== STATION MANAGEMENT =====")
            print("1. Add Station")
            print("2. View All Stations")
            print("3. Search Station")
            print("4. Update Station")
            print("5. Delete Station")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addStation()
            elif choice == "2":
                self.viewAllStations()
            elif choice == "3":
                self.searchStation()
            elif choice == "4":
                self.updateStation()
            elif choice == "5":
                self.deleteStation()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addStation(self):
        stationID = int(input("Enter Station ID: "))
        stationName = input("Enter Station Name: ")
        city = input("Enter City: ")
        address = input("Enter Address: ")
        status = input("Enter Status (Active/Inactive): ")

        station = Station(stationID, stationName, city, address, status)
        self.stationDAO.addStation(station)

    def viewAllStations(self):
        records = self.stationDAO.getAllStations()
        self.displayRecords("STATION DETAILS", records,
                            ["Station ID", "Station Name", "City", "Address", "Status"])

    def searchStation(self):
        stationID = int(input("Enter Station ID: "))
        record = self.stationDAO.getStationById(stationID)
        self.displayRecord("STATION DETAILS", record,
                           ["Station ID", "Station Name", "City", "Address", "Status"])

    def updateStation(self):
        stationID = int(input("Enter Station ID: "))
        station = self.stationDAO.getStationById(stationID)

        if station:
            stationName = input("Enter New Station Name: ")
            city = input("Enter New City: ")
            address = input("Enter New Address: ")
            status = input("Enter New Status (Active/Inactive): ")

            self.stationDAO.updateStation(stationID, stationName, city, address, status)
        else:
            print("Station not found!")

    def deleteStation(self):
        stationID = int(input("Enter Station ID: "))
        self.stationDAO.deleteStation(stationID)

    # ================= CHARGER MANAGEMENT =================

    def chargerMenu(self):

        while True:
            print("\n===== CHARGER MANAGEMENT =====")
            print("1. Add Charger")
            print("2. View All Chargers")
            print("3. Search Charger")
            print("4. Update Charger Status")
            print("5. Delete Charger")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addCharger()
            elif choice == "2":
                self.viewAllChargers()
            elif choice == "3":
                self.searchCharger()
            elif choice == "4":
                self.updateChargerStatus()
            elif choice == "5":
                self.deleteCharger()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addCharger(self):
        chargerID = int(input("Enter Charger ID: "))
        stationID = int(input("Enter Station ID: "))
        connectorTypeID = int(input("Enter Connector Type ID: "))
        powerRating = Decimal(input("Enter Power Rating: "))
        chargerStatus = input("Enter Status (Available/In Use/Maintenance): ")

        charger = Charger(chargerID, stationID, connectorTypeID, powerRating, chargerStatus)
        self.chargerDAO.addCharger(charger)

    def viewAllChargers(self):
        records = self.chargerDAO.getAllChargers()
        self.displayRecords("CHARGER DETAILS", records,
                            ["Charger ID", "Station ID", "Connector Type ID", "Power Rating", "Charger Status"])

    def searchCharger(self):
        chargerID = int(input("Enter Charger ID: "))
        record = self.chargerDAO.getChargerById(chargerID)
        self.displayRecord("CHARGER DETAILS", record,
                           ["Charger ID", "Station ID", "Connector Type ID", "Power Rating", "Charger Status"])

    def updateChargerStatus(self):
        chargerID = int(input("Enter Charger ID: "))
        status = input("Enter New Status (Available/In Use/Maintenance): ")
        self.chargerDAO.updateChargerStatus(chargerID, status)

    def deleteCharger(self):
        chargerID = int(input("Enter Charger ID: "))
        self.chargerDAO.deleteCharger(chargerID)

    # ================= CONNECTOR TYPE MANAGEMENT =================

    def connectorTypeMenu(self):

        while True:
            print("\n===== CONNECTOR TYPE MANAGEMENT =====")
            print("1. Add Connector Type")
            print("2. View All Connector Types")
            print("3. Search Connector Type")
            print("4. Update Connector Type")
            print("5. Delete Connector Type")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addConnectorType()
            elif choice == "2":
                self.viewAllConnectorTypes()
            elif choice == "3":
                self.searchConnectorType()
            elif choice == "4":
                self.updateConnectorType()
            elif choice == "5":
                self.deleteConnectorType()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addConnectorType(self):
        connectorTypeID = int(input("Enter Connector Type ID: "))
        connectorName = input("Enter Connector Name: ")
        description = input("Enter Description: ")

        connectorType = ConnectorType(connectorTypeID, connectorName, description)
        self.connectorTypeDAO.addConnectorType(connectorType)

    def viewAllConnectorTypes(self):
        records = self.connectorTypeDAO.getAllConnectorTypes()
        self.displayRecords("CONNECTOR TYPE DETAILS", records,
                            ["Connector Type ID", "Connector Name"])

    def searchConnectorType(self):
        connectorTypeID = int(input("Enter Connector Type ID: "))
        record = self.connectorTypeDAO.getConnectorTypeById(connectorTypeID)
        self.displayRecord("CONNECTOR TYPE DETAILS", record,
                           ["Connector Type ID", "Connector Name"])

    def updateConnectorType(self):
        connectorTypeID = int(input("Enter Connector Type ID: "))
        connectorName = input("Enter New Connector Name: ")
        description = input("Enter New Description: ")
        self.connectorTypeDAO.updateConnectorType(connectorTypeID, connectorName, description)

    def deleteConnectorType(self):
        connectorTypeID = int(input("Enter Connector Type ID: "))
        self.connectorTypeDAO.deleteConnectorType(connectorTypeID)

    # ================= DRIVER MANAGEMENT =================

    def driverMenu(self):

        while True:
            print("\n===== DRIVER MANAGEMENT =====")
            print("1. Add Driver")
            print("2. View All Drivers")
            print("3. Search Driver")
            print("4. Update Wallet Balance")
            print("5. Delete Driver")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addDriver()
            elif choice == "2":
                self.viewAllDrivers()
            elif choice == "3":
                self.searchDriver()
            elif choice == "4":
                self.updateWalletBalance()
            elif choice == "5":
                self.deleteDriver()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addDriver(self):
        driverID = int(input("Enter Driver ID: "))
        driverName = input("Enter Driver Name: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone: ")
        walletBalance = Decimal(input("Enter Wallet Balance: "))

        driver = Driver(driverID, driverName, email, phone, walletBalance)
        self.driverDAO.addDriver(driver)

    def viewAllDrivers(self):
        records = self.driverDAO.getAllDrivers()
        self.displayRecords("DRIVER DETAILS", records,
                            ["Driver ID", "Driver Name", "Email", "Phone", "Wallet Balance"])

    def searchDriver(self):
        driverID = int(input("Enter Driver ID: "))
        record = self.driverDAO.getDriverById(driverID)
        self.displayRecord("DRIVER DETAILS", record,
                           ["Driver ID", "Driver Name", "Email", "Phone", "Wallet Balance"])

    def updateWalletBalance(self):
        driverID = int(input("Enter Driver ID: "))
        amount = Decimal(input("Enter New Wallet Balance: "))
        self.driverDAO.updateWalletBalance(driverID, amount)

    def deleteDriver(self):
        driverID = int(input("Enter Driver ID: "))
        self.driverDAO.deleteDriver(driverID)

    # ================= VEHICLE MANAGEMENT =================

    def vehicleMenu(self):

        while True:
            print("\n===== VEHICLE MANAGEMENT =====")
            print("1. Add Vehicle")
            print("2. View All Vehicles")
            print("3. Search Vehicle")
            print("4. View Vehicles By Driver")
            print("5. Update Vehicle")
            print("6. Delete Vehicle")
            print("7. Add Supported Connector")
            print("8. View Supported Connectors")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addVehicle()
            elif choice == "2":
                self.viewAllVehicles()
            elif choice == "3":
                self.searchVehicle()
            elif choice == "4":
                self.viewVehiclesByDriver()
            elif choice == "5":
                self.updateVehicle()
            elif choice == "6":
                self.deleteVehicle()
            elif choice == "7":
                self.addVehicleConnector()
            elif choice == "8":
                self.viewVehicleConnectors()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addVehicle(self):
        vehicleID = int(input("Enter Vehicle ID: "))
        driverID = int(input("Enter Driver ID: "))
        registrationNumber = input("Enter Registration Number: ")
        brand = input("Enter Brand: ")
        model = input("Enter Model: ")

        vehicle = Vehicle(vehicleID, driverID, registrationNumber, brand, model)
        self.vehicleDAO.addVehicle(vehicle)

    def viewAllVehicles(self):
        records = self.vehicleDAO.getAllVehicles()
        self.displayRecords("VEHICLE DETAILS", records,
                            ["Vehicle ID", "Driver ID", "Registration Number", "Brand", "Model"])

    def searchVehicle(self):
        vehicleID = int(input("Enter Vehicle ID: "))
        record = self.vehicleDAO.getVehicleById(vehicleID)
        self.displayRecord("VEHICLE DETAILS", record,
                           ["Vehicle ID", "Driver ID", "Registration Number", "Brand", "Model"])

    def viewVehiclesByDriver(self):
        driverID = int(input("Enter Driver ID: "))
        records = self.vehicleDAO.getVehiclesByDriver(driverID)
        self.displayRecords("VEHICLES BY DRIVER", records,
                            ["Vehicle ID", "Driver ID", "Registration Number", "Brand", "Model"])

    def updateVehicle(self):
        vehicleID = int(input("Enter Vehicle ID: "))
        registrationNumber = input("Enter New Registration Number: ")
        brand = input("Enter New Brand: ")
        model = input("Enter New Model: ")
        self.vehicleDAO.updateVehicle(vehicleID, registrationNumber, brand, model)

    def deleteVehicle(self):
        vehicleID = int(input("Enter Vehicle ID: "))
        self.vehicleDAO.deleteVehicle(vehicleID)

    def addVehicleConnector(self):
        vehicleID = int(input("Enter Vehicle ID: "))
        connectorTypeID = int(input("Enter Connector Type ID: "))
        self.vehicleDAO.addVehicleConnector(vehicleID, connectorTypeID)

    def viewVehicleConnectors(self):
        vehicleID = int(input("Enter Vehicle ID: "))
        records = self.vehicleDAO.getVehicleConnectors(vehicleID)
        self.displayRecords("SUPPORTED CONNECTORS", records,
                            ["Connector Type ID", "Connector Name"])

    # ================= RESERVATION MANAGEMENT =================

    def reservationMenu(self):

        while True:
            print("\n===== RESERVATION MANAGEMENT =====")
            print("1. Add Reservation")
            print("2. View All Reservations")
            print("3. Search Reservation")
            print("4. View Reservations By Driver")
            print("5. Update Reservation Status")
            print("6. Cancel Reservation")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addReservation()
            elif choice == "2":
                self.viewAllReservations()
            elif choice == "3":
                self.searchReservation()
            elif choice == "4":
                self.viewReservationsByDriver()
            elif choice == "5":
                self.updateReservationStatus()
            elif choice == "6":
                self.cancelReservation()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addReservation(self):
        reservationID = int(input("Enter Reservation ID: "))
        driverID = int(input("Enter Driver ID: "))
        vehicleID = int(input("Enter Vehicle ID: "))
        chargerID = int(input("Enter Charger ID: "))

        print("Enter date and time in YYYY-MM-DD HH:MM format")
        startTime = datetime.strptime(input("Enter Start Time: "), "%Y-%m-%d %H:%M")
        endTime = datetime.strptime(input("Enter End Time: "), "%Y-%m-%d %H:%M")

        reservationStatus = input("Enter Status (Requested/Confirmed/Completed/Cancelled): ")

        reservation = Reservation(reservationID, driverID, vehicleID, chargerID,
                                   startTime, endTime, reservationStatus)
        self.reservationDAO.addReservation(reservation)

    def viewAllReservations(self):
        records = self.reservationDAO.getAllReservations()
        self.displayRecords("RESERVATION DETAILS", records,
                            ["Reservation ID", "Driver ID", "Vehicle ID", "Charger ID",
                             "Start Time", "End Time", "Reservation Status"])

    def searchReservation(self):
        reservationID = int(input("Enter Reservation ID: "))
        record = self.reservationDAO.getReservationById(reservationID)
        self.displayRecord("RESERVATION DETAILS", record,
                           ["Reservation ID", "Driver ID", "Vehicle ID", "Charger ID",
                            "Start Time", "End Time", "Reservation Status"])

    def viewReservationsByDriver(self):
        driverID = int(input("Enter Driver ID: "))
        records = self.reservationDAO.getReservationsByDriver(driverID)
        self.displayRecords("RESERVATIONS BY DRIVER", records,
                            ["Reservation ID", "Driver ID", "Vehicle ID", "Charger ID",
                             "Start Time", "End Time", "Reservation Status"])

    def updateReservationStatus(self):
        reservationID = int(input("Enter Reservation ID: "))
        status = input("Enter New Status (Requested/Confirmed/Completed/Cancelled): ")
        self.reservationDAO.updateReservationStatus(reservationID, status)

    def cancelReservation(self):
        reservationID = int(input("Enter Reservation ID: "))
        self.reservationDAO.cancelReservation(reservationID)

    # ================= CHARGING SESSION MANAGEMENT =================

    def chargingSessionMenu(self):

        while True:
            print("\n===== CHARGING SESSION MANAGEMENT =====")
            print("1. Add Charging Session")
            print("2. View All Charging Sessions")
            print("3. Search Charging Session")
            print("4. Search Session By Reservation")
            print("5. Update Energy Consumed")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addChargingSession()
            elif choice == "2":
                self.viewAllChargingSessions()
            elif choice == "3":
                self.searchChargingSession()
            elif choice == "4":
                self.searchSessionByReservation()
            elif choice == "5":
                self.updateEnergyConsumed()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addChargingSession(self):
        sessionID = int(input("Enter Session ID: "))
        reservationID = int(input("Enter Reservation ID: "))

        print("Enter date and time in YYYY-MM-DD HH:MM format")
        startTime = datetime.strptime(input("Enter Start Time: "), "%Y-%m-%d %H:%M")
        endTime = datetime.strptime(input("Enter End Time: "), "%Y-%m-%d %H:%M")

        energyConsumed = Decimal(input("Enter Energy Consumed (kWh): "))

        session = ChargingSession(sessionID, reservationID, startTime, endTime, energyConsumed)
        self.chargingSessionDAO.addChargingSession(session)

    def viewAllChargingSessions(self):
        records = self.chargingSessionDAO.getAllChargingSessions()
        self.displayRecords("CHARGING SESSION DETAILS", records,
                            ["Session ID", "Reservation ID", "Start Time",
                             "End Time", "Energy Consumed (kWh)"])

    def searchChargingSession(self):
        sessionID = int(input("Enter Session ID: "))
        record = self.chargingSessionDAO.getChargingSessionById(sessionID)
        self.displayRecord("CHARGING SESSION DETAILS", record,
                           ["Session ID", "Reservation ID", "Start Time",
                            "End Time", "Energy Consumed (kWh)"])

    def searchSessionByReservation(self):
        reservationID = int(input("Enter Reservation ID: "))
        record = self.chargingSessionDAO.getSessionByReservation(reservationID)
        self.displayRecord("CHARGING SESSION DETAILS", record,
                           ["Session ID", "Reservation ID", "Start Time",
                            "End Time", "Energy Consumed (kWh)"])

    def updateEnergyConsumed(self):
        sessionID = int(input("Enter Session ID: "))
        energyConsumed = Decimal(input("Enter New Energy Consumed (kWh): "))
        self.chargingSessionDAO.updateEnergyConsumed(sessionID, energyConsumed)

    # ================= INVOICE MANAGEMENT =================

    def invoiceMenu(self):

        while True:
            print("\n===== INVOICE MANAGEMENT =====")
            print("1. Add Invoice")
            print("2. View All Invoices")
            print("3. Search Invoice")
            print("4. Search Invoice By Session")
            print("5. Update Payment Status")
            print("6. Pay Invoice Using Wallet")
            print("0. Back")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.addInvoice()
            elif choice == "2":
                self.viewAllInvoices()
            elif choice == "3":
                self.searchInvoice()
            elif choice == "4":
                self.searchInvoiceBySession()
            elif choice == "5":
                self.updatePaymentStatus()
            elif choice == "6":
                self.payInvoice()
            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def addInvoice(self):
        invoiceID = int(input("Enter Invoice ID: "))
        sessionID = int(input("Enter Session ID: "))
        amount = Decimal(input("Enter Invoice Amount: "))

        invoiceDate = datetime.strptime(input("Enter Invoice Date (YYYY-MM-DD): "),
                                        "%Y-%m-%d")

        paymentStatus = input("Enter Payment Status (Pending/Failed): ")

        invoice = Invoice(invoiceID, sessionID, amount, invoiceDate, paymentStatus)
        self.invoiceDAO.addInvoice(invoice)

    def viewAllInvoices(self):
        records = self.invoiceDAO.getAllInvoices()
        self.displayRecords("INVOICE DETAILS", records,
                            ["Invoice ID", "Session ID", "Amount (Rs.)",
                             "Invoice Date", "Payment Status"])

    def searchInvoice(self):
        invoiceID = int(input("Enter Invoice ID: "))
        record = self.invoiceDAO.getInvoiceById(invoiceID)
        self.displayRecord("INVOICE DETAILS", record,
                           ["Invoice ID", "Session ID", "Amount (Rs.)",
                            "Invoice Date", "Payment Status"])

    def searchInvoiceBySession(self):
        sessionID = int(input("Enter Session ID: "))
        record = self.invoiceDAO.getInvoiceBySession(sessionID)
        self.displayRecord("INVOICE DETAILS", record,
                           ["Invoice ID", "Session ID", "Amount (Rs.)",
                            "Invoice Date", "Payment Status"])

    def updatePaymentStatus(self):
        invoiceID = int(input("Enter Invoice ID: "))
        paymentStatus = input("Enter Payment Status (Pending/Failed): ")
        self.invoiceDAO.updatePaymentStatus(invoiceID, paymentStatus)

    def payInvoice(self):
        invoiceID = int(input("Enter Invoice ID: "))
        self.invoiceDAO.payInvoice(invoiceID)


if __name__ == "__main__":

    try:
        application = MainModule()
        application.mainMenu()

    except ValueError:
        print("Invalid input! Please enter the correct data type.")

    except InvalidOperation:
        print("Invalid monetary or decimal value entered.")

    except Exception as e:
        print("Application Error:", e)
