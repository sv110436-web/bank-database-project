import mysql.connector
from getpass import getpass

mycon = None
mycur = None

try:
    # Step 1: Connect to MySQL
    mycon = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Enter MySQL password: ")
    )
    print("Connected Successfully to MySQL")
    mycur = mycon.cursor()

    # Step 2: Create and select the database
    mycur.execute("CREATE DATABASE IF NOT EXISTS BankDB")
    print("Database Created Successfully")
    mycur.execute("USE BankDB")

    # Step 3: Create the tables
    mycur.execute("""
    CREATE TABLE IF NOT EXISTS Customers(
        customer_id INT AUTO_INCREMENT PRIMARY KEY,
        first_name VARCHAR(50),
        last_name VARCHAR(50),
        phone VARCHAR(15),
        address VARCHAR(100)
    )
    """)

    mycur.execute("""
    CREATE TABLE IF NOT EXISTS Accounts(
        account_no BIGINT PRIMARY KEY,
        customer_id INT,
        account_type VARCHAR(20),
        balance DECIMAL(10,2),
        FOREIGN KEY(customer_id) REFERENCES Customers(customer_id)
    )
    """)

    mycur.execute("""
    CREATE TABLE IF NOT EXISTS BankTransactions(
        transaction_id INT AUTO_INCREMENT PRIMARY KEY,
        account_no BIGINT,
        transaction_type VARCHAR(20),
        amount DECIMAL(10,2),
        transaction_date DATETIME,
        FOREIGN KEY(account_no) REFERENCES Accounts(account_no)
    )
    """)
    print("Tables Created Successfully")

    # Step 4: Insert sample data
    mycur.execute("""
    INSERT IGNORE INTO Customers
    (customer_id, first_name, last_name, phone, address)
    VALUES
    (1, 'John', 'Smith', '1234567890', 'New York'),
    (2, 'Emma', 'Johnson', '2345678901', 'Chicago'),
    (3, 'Michael', 'Brown', '3456789012', 'Los Angeles')
    """)

    mycur.execute("""
    INSERT IGNORE INTO Accounts
    (account_no, customer_id, account_type, balance)
    VALUES
    (10001, 1, 'Savings', 5000.00),
    (10002, 2, 'Current', 12000.00),
    (10003, 3, 'Savings', 8000.00)
    """)

    mycur.execute("""
    INSERT IGNORE INTO BankTransactions
    (transaction_id, account_no, transaction_type, amount, transaction_date)
    VALUES
    (1, 10001, 'Deposit', 5000.00, NOW()),
    (2, 10002, 'Deposit', 12000.00, NOW()),
    (3, 10003, 'Deposit', 8000.00, NOW())
    """)

    mycon.commit()
    print("Sample Data Inserted Successfully")

    # Step 5: Verify the tables and data
    mycur.execute("SHOW TABLES")
    print("\nTables in BankDB:")
    for table in mycur.fetchall():
        print(table[0])

    for name in ("Customers", "Accounts", "BankTransactions"):
        mycur.execute(f"SELECT * FROM {name}")
        print(f"\n{name}:")
        for row in mycur.fetchall():
            print(row)

except mysql.connector.Error as err:
    print("Error:", err)

finally:
    # Close the cursor and connection
    if mycur is not None:
        mycur.close()
    if mycon is not None and mycon.is_connected():
        mycon.close()
        print("\nConnection Closed")