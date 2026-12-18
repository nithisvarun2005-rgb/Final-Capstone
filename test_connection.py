from util.DBConnection import DBConnection

connection = DBConnection.getConnection()

if connection:
    print("Connection test successful!")
    connection.close()
else:
    print("Connection test failed!")
