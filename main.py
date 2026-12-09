import mysql.connector as mysql
import sys

try:
    connectionObject = mysql.connect(
            host = "localhost",
            user = "root",
            password = "",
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

    choice = int(input("Enter your choice: "))

    match choice:
        case 1 | 2:
            authentication(choice)
        case 3:
            registerDashboard()
        case _:
            print("Invalid Choice")

def authentication(userChoice):
    course = input("Enter course: ")
    userId = input("Enter userId or phone number: ")
    password = input("Enter password: ")

    isAuthentic = userAuthentication(userId, password, userChoice)

    if not isAuthentic:
        print("Wrong Password or User ID")
        return

    if userChoice == 1:
        newAdmissionDashboard(userId)
    elif userChoice == 2:
        userDashboard(userId)

def userAuthentication(userId, password, userChoice):
    if userChoice == 1:
        query = "SELECT * FROM users WHERE phone = %s AND password = %s"
    elif userChoice == 2:
        query = "SELECT * FROM students WHERE phone = %s AND password = %s"
    cursor.execute(query, (userId, password))

    user = cursor.fetchone()

    if user:
        return True
    return False

def userDashboard(userId):
    print("+---------------------------------------------+")
    print("|             User Dashboard                  |")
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

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            onlinePayment(userId)
        case 2:
            acknowlegment(userId)
        case 3:
            classTestAdmit(userId)
        case 4:
            feeRecieptGeneration(userId)
        case 5:
            loanDetailsEntry(userId)
        case 6:
            pass
        case 7:
            pass
        case 8:
            placementDataFillup(userId)
        case _:
            print("Invalid Input")

def newAdmissionDashboard(userId):
    print("+---------------------------------------------+")
    print("|         New Admission Dashboard             |")
    print("+---------------------------------------------+")
    print("|    Enter 1 for Add/Edit application         |")
    print("|    Enter 2 for Online payment               |")
    print("|    Enter 3 for Download application         |")
    print("|    Enter 4 for Fee reciept Generation       |")
    print("|    Enter 5 for Application reciept download |")
    print("|    Enter 6 for Payment reciept download     |")
    print("+---------------------------------------------+")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            modifyApplication(userId)
        case 2:
            onlinePayment(userId)
        case 3:
            downloadApplication(userId)
        case 4:
            feeRecieptGeneration(userId)
        case 5:
            applicationReciept(userId)
        case 6:
            paymentReciept(userId)
        case _:
            print("Invalid Input")
            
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

def onlinePayment(userId):
    pass
def acknowlegment(userId):
    pass
def classTestAdmit(userId):
    pass
def feeRecieptGeneration(userId):
    pass
def loanDetailsEntry(userId):
    pass
def placementDataFillup(userId):
    pass

def modifyApplication(userId):
    pass
def downloadApplication(userId):
    pass
def applicationReciept(userId):
    pass
def paymentReciept(userId):
    pass

if __name__ == "__main__":

    main()
