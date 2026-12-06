import mysql.connector as mysql
import sys

try:
    connectionObject = mysql.connect(
            host = "localhost",
            user = "root",
            password = "Rudra",
            database = "hit_student_portal"
        )

    if connectionObject.is_connected():
        cursor = connectionObject.cursor()
except:
    print("Database connection failed")
    sys.exit()

def main():
    loginScreen()

def loginScreen():
    print("+------------------------------------+")
    print("|                Login               |")
    print("+------------------------------------+")
    print("|    Enter 1 for New Admission       |")
    print("|    Enter 2 for Existing Student    |")
    print("|    Enter 3 for Register Student    |")
    print("+------------------------------------+")

    choice = int(input())

    match choice:
        case 1:
            authentication(choice)
        case 2:
            authentication(choice)
        case 3:
            registerDashboard()
        case _:
            print("Invalid Choice")

def authentication(userChoice):
    course = input("Enter course: ")
    userId = input("Enter userId or phone number: ")
    password = input("Enter password: ")

    isAuthentic = userAuthentication(userId, password)

    if not isAuthentic:
        print("Wrong Password or User ID")
        return

    if userChoice == 1:
        newAdmissionDashboard()
    if userChoice == 2:
        userDashboard()

def userAuthentication(userId, password):
    query = "SELECT * FROM users WHERE phone = %s AND password = %s"
    cursor.execute(query, (userId, password))

    user = cursor.fetchone()

    if user:
        return True
    return False

def userDashboard():
    print("+---------------------------------------------+")
    print("|         User Dashboard                      |")
    print("+---------------------------------------------+")
    print("|    Enter 1 for Online Payment               |")
    print("|    Enter 2 for Acknowlegment                |")
    print("|    Enter 3 for Class test admit             |")
    print("|    Enter 4 for Fee reciept generation       |")
    print("|    Enter 5 for Loan details entry           |")
    print("|    Enter 6 for Coming Soon                  |")
    print("|    Enter 7 for Coming Soon                  |")
    print("|    Enter 8 for Placement data fillup        |")
    print("+---------------------------------------------+")

    choice = int(input())

    match choice:
        case 1:
            onlinePayment()
        case 2:
            acknowlegment()
        case 3:
            classTestAdmit()
        case 4:
            feeRecieptGeneration()
        case 5:
            loanDetailsEntry()
        case 6:
            pass
        case 7:
            pass
        case 8:
            placementDataFillup()
        case _:
            print("Invalid Input")

def newAdmissionDashboard():
    pass
            
def registerDashboard():
    try:
        name = input("Enter full name: ")
        phone = input("Enter phone number: ")
        course = input("Enter course: ")
        admissionType = input("Admission through: ")
        enterenceRoll = input("Enter enterence roll number: ")
        password = input("Enter password: ")

        query = "INSERT INTO users (name, phone, course, admission_type, entrance_roll, password) VALUES (%s, %s, %s, %s, %s, %s)"
        cursor.execute(query,(name, phone, course, admissionType, enterenceRoll, password))
        
        connectionObject.commit()
    except:
        print("Registration Failed")
        
if __name__ == "__main__":

    main()

    
