CREATE DATABASE SmartEVChargingDB;
USE SmartEVChargingDB;

-- 1. STATION
CREATE TABLE Station (
    StationID INT PRIMARY KEY,
    StationName VARCHAR(100) NOT NULL,
    City VARCHAR(50) NOT NULL,
    Address VARCHAR(200) NOT NULL,
    Status VARCHAR(20) NOT NULL
        CHECK (Status IN ('Active', 'Inactive'))
);

-- 2. CONNECTOR TYPE
CREATE TABLE ConnectorType (
    ConnectorTypeID INT PRIMARY KEY,
    ConnectorName VARCHAR(50) NOT NULL UNIQUE,
    Description VARCHAR(200)
);

-- 3. DRIVER
CREATE TABLE Driver (
    DriverID INT PRIMARY KEY,
    DriverName VARCHAR(100) NOT NULL,
    Email VARCHAR(100) NOT NULL UNIQUE,
    Phone VARCHAR(15) NOT NULL UNIQUE,
    WalletBalance DECIMAL(10,2) NOT NULL
        CHECK (WalletBalance >= 0)
);

-- 4. VEHICLE
CREATE TABLE Vehicle (
    VehicleID INT PRIMARY KEY,
    DriverID INT NOT NULL,
    RegistrationNumber VARCHAR(20) NOT NULL UNIQUE,
    Brand VARCHAR(50) NOT NULL,
    Model VARCHAR(50) NOT NULL,
    FOREIGN KEY (DriverID) REFERENCES Driver(DriverID)
);

-- 5. CHARGER
CREATE TABLE Charger (
    ChargerID INT PRIMARY KEY,
    StationID INT NOT NULL,
    ConnectorTypeID INT NOT NULL,
    PowerRating DECIMAL(6,2) NOT NULL,
    ChargerStatus VARCHAR(20) NOT NULL
        CHECK (ChargerStatus IN ('Available', 'In Use', 'Maintenance')),
    FOREIGN KEY (StationID) REFERENCES Station(StationID),
    FOREIGN KEY (ConnectorTypeID) REFERENCES ConnectorType(ConnectorTypeID)
);


-- 6. VEHICLE CONNECTOR (JUNCTION TABLE)
CREATE TABLE VehicleConnector (
    VehicleID INT NOT NULL,
    ConnectorTypeID INT NOT NULL,
    PRIMARY KEY (VehicleID, ConnectorTypeID),
    FOREIGN KEY (VehicleID) REFERENCES Vehicle(VehicleID),
    FOREIGN KEY (ConnectorTypeID) REFERENCES ConnectorType(ConnectorTypeID)
);

-- 7. RESERVATION
CREATE TABLE Reservation (
    ReservationID INT PRIMARY KEY,
    DriverID INT NOT NULL,
    VehicleID INT NOT NULL,
    ChargerID INT NOT NULL,
    StartTime DATETIME NOT NULL,
    EndTime DATETIME NOT NULL,
    ReservationStatus VARCHAR(20) NOT NULL
        CHECK (ReservationStatus IN
        ('Requested', 'Confirmed', 'Completed', 'Cancelled')),
    FOREIGN KEY (DriverID) REFERENCES Driver(DriverID),
    FOREIGN KEY (VehicleID) REFERENCES Vehicle(VehicleID),
    FOREIGN KEY (ChargerID) REFERENCES Charger(ChargerID),
    CHECK (EndTime > StartTime)
);

-- 8. CHARGING SESSION
CREATE TABLE ChargingSession (
    SessionID INT PRIMARY KEY,
    ReservationID INT NOT NULL UNIQUE,
    StartTime DATETIME NOT NULL,
    EndTime DATETIME NOT NULL,
    EnergyConsumed DECIMAL(10,2) NOT NULL
        CHECK (EnergyConsumed >= 0),
    FOREIGN KEY (ReservationID) REFERENCES Reservation(ReservationID),
    CHECK (EndTime >= StartTime)
);

-- 9. INVOICE
CREATE TABLE Invoice (
    InvoiceID INT PRIMARY KEY,
    SessionID INT NOT NULL UNIQUE,
    Amount DECIMAL(10,2) NOT NULL
        CHECK (Amount >= 0),
    InvoiceDate DATE NOT NULL,
    PaymentStatus VARCHAR(20) NOT NULL
        CHECK (PaymentStatus IN ('Paid', 'Pending', 'Failed')),
    FOREIGN KEY (SessionID) REFERENCES ChargingSession(SessionID)
);

--Inserting Values to the tables

INSERT INTO Station
    (StationID, StationName, City, Address, Status)
VALUES
(1, 'Green Charge Central', 'Chennai', 'Anna Salai', 'Active'),
(2, 'Eco Power Hub', 'Coimbatore', 'Avinashi Road', 'Active'),
(3, 'EV Fast Point', 'Bangalore', 'MG Road', 'Active'),
(4, 'Future Energy Station', 'Hyderabad', 'Hitech City', 'Active'),
(5, 'Clean Drive Hub', 'Chennai', 'OMR', 'Active'),
(6, 'Smart EV Station', 'Madurai', 'KK Nagar', 'Active'),
(7, 'Power Drive Hub', 'Salem', 'Five Roads', 'Active'),
(8, 'Eco Mobility Point', 'Trichy', 'Thillai Nagar', 'Active'),
(9, 'Fast Charge Center', 'Erode', 'Perundurai Road', 'Active'),
(10, 'Green Energy Hub', 'Bangalore', 'Whitefield', 'Active');

INSERT INTO ConnectorType
    (ConnectorTypeID, ConnectorName, Description)
VALUES
(1, 'CCS2', 'Combined Charging System Type 2'),
(2, 'CHAdeMO', 'DC fast charging connector'),
(3, 'Type 2', 'AC charging connector'),
(4, 'GB/T', 'Chinese charging standard'),
(5, 'Type 1', 'Single phase AC connector'),
(6, 'CCS1', 'Combined Charging System Type 1'),
(7, 'Tesla NACS', 'North American Charging Standard'),
(8, 'J1772', 'AC charging connector standard'),
(9, 'Mennekes', 'European Type 2 connector'),
(10, 'GB/T DC', 'Chinese DC fast charging connector');

INSERT INTO Driver
    (DriverID, DriverName, Email, Phone, WalletBalance)
VALUES
(1, 'Arun Kumar', 'arun@gmail.com', '9876500001', 5000),
(2, 'Priya Sharma', 'priya@gmail.com', '9876500002', 4500),
(3, 'Rahul Das', 'rahul@gmail.com', '9876500003', 6000),
(4, 'Divya Raj', 'divya@gmail.com', '9876500004', 3500),
(5, 'Karthik M', 'karthik@gmail.com', '9876500005', 7000),
(6, 'Sneha R', 'sneha@gmail.com', '9876500006', 4000),
(7, 'Vijay Kumar', 'vijay@gmail.com', '9876500007', 5500),
(8, 'Meena S', 'meena@gmail.com', '9876500008', 3000),
(9, 'Ajay Kumar', 'ajay@gmail.com', '9876500009', 6500),
(10, 'Nisha P', 'nisha@gmail.com', '9876500010', 5000);

INSERT INTO Vehicle
    (VehicleID, DriverID, RegistrationNumber, Brand, Model)
VALUES
(1, 1, 'TN01AB1001', 'Tata', 'Nexon EV'),
(2, 2, 'TN02CD1002', 'MG', 'ZS EV'),
(3, 3, 'TN03EF1003', 'Hyundai', 'Kona Electric'),
(4, 4, 'TN04GH1004', 'Mahindra', 'XUV400'),
(5, 5, 'TN05IJ1005', 'Tata', 'Tiago EV'),
(6, 6, 'TN06KL1006', 'BYD', 'Atto 3'),
(7, 7, 'TN07MN1007', 'Kia', 'EV6'),
(8, 8, 'TN08OP1008', 'Volvo', 'XC40 Recharge'),
(9, 9, 'TN09QR1009', 'BMW', 'iX1'),
(10, 10, 'TN10ST1010', 'Citroen', 'eC3');

INSERT INTO Charger
    (ChargerID, StationID, ConnectorTypeID, PowerRating, ChargerStatus)
VALUES
(1, 1, 1, 60, 'Available'),
(2, 2, 3, 22, 'Available'),
(3, 3, 2, 50, 'Available'),
(4, 4, 4, 40, 'Available'),
(5, 5, 1, 60, 'Available'),
(6, 6, 5, 30, 'Available'),
(7, 7, 6, 50, 'Available'),
(8, 8, 7, 75, 'Available'),
(9, 9, 8, 22, 'Available'),
(10, 10, 9, 60, 'Available');

--Junction Table
INSERT INTO VehicleConnector
    (VehicleID, ConnectorTypeID)
VALUES
(1, 1),
(1, 3),
(2, 1),
(2, 2),
(3, 1),
(3, 3),
(4, 1),
(4, 4),
(5, 3),
(5, 5),
(6, 1),
(6, 4),
(7, 6),
(7, 7),
(8, 1),
(8, 9),
(9, 1),
(9, 7),
(10, 3),
(10, 5);

INSERT INTO Reservation
    (ReservationID, DriverID, VehicleID, ChargerID,
     StartTime, EndTime, ReservationStatus)
VALUES
(1, 1, 1, 1, '2026-11-01 09:00', '2026-11-01 10:00', 'Completed'),
(2, 2, 2, 5, '2026-11-01 11:00', '2026-11-01 12:00', 'Completed'),
(3, 3, 3, 2, '2026-11-02 09:00', '2026-11-02 10:00', 'Completed'),
(4, 4, 4, 4, '2026-11-02 11:00', '2026-11-02 12:00', 'Completed'),
(5, 5, 5, 9, '2026-11-03 09:00', '2026-11-03 10:00', 'Completed'),
(6, 6, 6, 1, '2026-11-03 11:00', '2026-11-03 12:00', 'Completed'),
(7, 7, 7, 7, '2026-11-04 09:00', '2026-11-04 10:00', 'Completed'),
(8, 8, 8, 10, '2026-11-04 11:00', '2026-11-04 12:00', 'Completed'),
(9, 9, 9, 8, '2026-11-05 09:00', '2026-11-05 10:00', 'Completed'),
(10, 10, 10, 2, '2026-11-05 11:00', '2026-11-05 12:00', 'Completed');

INSERT INTO ChargingSession
    (SessionID, ReservationID, StartTime, EndTime, EnergyConsumed)
VALUES
(1, 1, '2026-11-01 09:00', '2026-11-01 10:00', 20),
(2, 2, '2026-11-01 11:00', '2026-11-01 12:00', 25),
(3, 3, '2026-11-02 09:00', '2026-11-02 10:00', 30),
(4, 4, '2026-11-02 11:00', '2026-11-02 12:00', 15),
(5, 5, '2026-11-03 09:00', '2026-11-03 10:00', 35),
(6, 6, '2026-11-03 11:00', '2026-11-03 12:00', 40),
(7, 7, '2026-11-04 09:00', '2026-11-04 10:00', 18),
(8, 8, '2026-11-04 11:00', '2026-11-04 12:00', 22),
(9, 9, '2026-11-05 09:00', '2026-11-05 10:00', 28),
(10, 10, '2026-11-05 11:00', '2026-11-05 12:00', 32);

--the charging tariff is ₹15 per kWh
INSERT INTO Invoice
    (InvoiceID, SessionID, Amount, InvoiceDate, PaymentStatus)
VALUES
(1, 1, 300, '2026-11-01', 'Paid'),
(2, 2, 375, '2026-11-01', 'Paid'),
(3, 3, 450, '2026-11-02', 'Paid'),
(4, 4, 225, '2026-11-02', 'Paid'),
(5, 5, 525, '2026-11-03', 'Paid'),
(6, 6, 600, '2026-11-03', 'Paid'),
(7, 7, 270, '2026-11-04', 'Paid'),
(8, 8, 330, '2026-11-04', 'Paid'),
(9, 9, 420, '2026-11-05', 'Paid'),
(10, 10, 480, '2026-11-05', 'Paid');


SELECT * FROM Station;
SELECT * FROM ConnectorType;
SELECT * FROM Driver;
SELECT * FROM Vehicle;
SELECT * FROM Charger;
SELECT * FROM VehicleConnector;
SELECT * FROM Reservation;
SELECT * FROM ChargingSession;
SELECT * FROM Invoice;