# Smart EV Charging Network Manager

## 1. Project Description

The **Smart EV Charging Network Manager** is a Python-based application designed to manage electric vehicle (EV) charging operations efficiently.

The system provides functionalities to manage drivers, vehicles, charging stations, chargers, connector types, reservations, charging sessions, and invoices.

It uses Microsoft SQL Server to store structured application data and MongoDB to maintain activity logs.

## 2. Objectives

- Manage EV drivers and their registered vehicles.
- Maintain charging station and charger information.
- Manage different connector types and vehicle compatibility.
- Handle charging reservations.
- Track charging sessions and energy consumption.
- Generate invoices and process wallet payments.
- Maintain application activity logs using MongoDB.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Microsoft SQL Server | Relational database |
| MongoDB | Activity logging |
| PyODBC | Python-SQL Server connectivity |
| PyMongo | Python-MongoDB connectivity |
| unittest | Automated unit testing |
| Git and GitHub | Version control |

## 4. Main Modules

### Driver Management
- Add, view, update, and delete driver details.
- Manage driver wallet balances.

### Vehicle Management
- Register and manage vehicles.
- Associate vehicles with compatible connector types.

### Station Management
- Add, view, update, and delete charging stations.

### Charger Management
- Manage chargers and their status.
- Track charger availability and maintenance status.

### Connector Type Management
- Maintain supported connector types.

### Reservation Management
- Create and manage charging reservations.
- Prevent overlapping reservations.
- Prevent reservations for chargers under maintenance.

### Charging Session Management
- Record charging sessions.
- Track energy consumption.

### Invoice Management
- Generate and manage invoices.
- Process payments using the driver's wallet.
- Prevent payment when the wallet balance is insufficient.

## 5. Database Design

The project uses the following SQL Server tables:

1. Station
2. ConnectorType
3. Driver
4. Vehicle
5. Charger
6. VehicleConnector
7. Reservation
8. ChargingSession
9. Invoice

The `VehicleConnector` table establishes a many-to-many relationship between vehicles and connector types.

MongoDB is used for storing application activity logs in the `ActivityLogs` collection.

## 6. Project Structure

```text
SmartEV_Charging_Nerwork_Manager/
│
├── dao/
│   ├── DriverDAO.py
│   ├── VehicleDAO.py
│   ├── StationDAO.py
│   ├── ChargerDAO.py
│   ├── ConnectorTypeDAO.py
│   ├── ReservationDAO.py
│   ├── ChargingSessionDAO.py
│   └── InvoiceDAO.py
│
├── entity/
├── exception/
├── main/
│   └── main.py
│
├── tests/
│   ├── test_driver.py
│   ├── test_vehicle.py
│   ├── test_station.py
│   ├── test_charger.py
│   ├── test_connector_type.py
│   ├── test_reservation.py
│   ├── test_charging_session.py
│   └── test_invoice.py
│
├── util/
│   ├── DBConnection.py
│   ├── DBPropertyUtil.py
│   └── MongoDBConnection.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Configuration

### Prerequisites

- Python 3.12
- Microsoft SQL Server
- SQL Server ODBC Driver 18
- MongoDB Server
- PyCharm or another Python IDE

### Install Required Packages

```bash
pip install -r requirements.txt
```

### Configure SQL Server

Create a `database.properties` file inside the `util` folder.

Configure the database connection:

```ini
[database]
DRIVER = ODBC Driver 18 for SQL Server
SERVER = localhost
DATABASE = SmartEVChargingDB
Trusted_Connection = yes
TrustServerCertificate = yes
```

Update the values according to your SQL Server configuration.

### Configure MongoDB

Ensure that MongoDB is running locally.

Connection URI:

```text
mongodb://localhost:27017/
```

Database name:

```text
SmartEVChargingDB
```

Collection name:

```text
ActivityLogs
```

## 8. Running the Application

1. Start SQL Server.
2. Start MongoDB.
3. Verify the database configuration.
4. Open the project in PyCharm.
5. Run the following file:

```bash
python -m main.main
```

## 9. Automated Unit Testing

The project uses Python's `unittest` framework to verify individual DAO methods.

A total of **72 automated unit test cases** have been implemented across the eight DAO classes.

Run all test cases using:

```bash
python -m unittest discover -s tests -v
```

The tests use mocking to simulate database interactions and verify individual component behaviour without modifying actual database records.

## 10. Business Rules

- **BR1:** Reservations for the same charger must not overlap.
- **BR2:** A vehicle can reserve only a charger that supports a compatible connector type.
- **BR3:** Chargers under maintenance cannot be reserved.
- **BR4:** An invoice cannot be paid if the driver's wallet balance is insufficient.

## 11. Version Control

Git is used for version control, and GitHub is used to host the project repository.

GitHub Repository:

[Smart EV Charging Network Manager – Final Capstone](https://github.com/nithisvarun2005-rgb/Final-Capstone.git)

## 12. Conclusion

The Smart EV Charging Network Manager provides a structured approach to managing EV charging operations. By integrating Python, SQL Server, and MongoDB, the application supports charging management, reservation handling, payment processing, and activity logging.
