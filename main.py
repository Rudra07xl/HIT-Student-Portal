import mysql.connector as mysql
import sys

def main():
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

    loginScreen()

def loginScreen():
    print("+------------------------------------+")
    print("|                Login               |")
    print("+------------------------------------+")
    print("|    Enter 1 for New Admission       |")
    print("|    Enter 2 for Existing Student    |")
    print("+------------------------------------+")

    choice = int(input())

    match choice:
        case 1:
            registerDashboard()
        case 2:
            authentication()
        case _:
            print("Invalid Choice")

def authentication():
    course = input()
    userId = input()
    password = input()

    isAuthentic = userAuthentication(userId, password)

    if isAuthentic:
        userDashboard()
    else:
        print("Wrong Password or User ID")

def userAuthentication(userId, password):
    pass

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
            

def registerDashboard():
    pass

if __name__ == "__main__":
    
    main()

    
