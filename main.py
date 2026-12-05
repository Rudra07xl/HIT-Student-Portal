import mysql.connector as mysql

def loginScreen():
    printf("+------------------------------------+")
    printf("|                Login               |")
    printf("+------------------------------------+")
    printf("|    Enter 1 for New Admission       |")
    printf("|    Enter 2 for Existing Student    |")
    printf("+------------------------------------+")

    choice = input()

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

def userDashboard():
    printf("+---------------------------------------------+")
    printf("|         User Dashboard                      |")
    printf("+---------------------------------------------+")
    printf("|    Enter 1 for Online Payment               |")
    printf("|    Enter 2 for Acknowlegment                |")
    printf("|    Enter 3 for Class test admit             |")
    printf("|    Enter 4 for Fee reciept generation       |")
    printf("|    Enter 5 for Loan details entry           |")
    printf("|    Enter 6 for Coming Soon                  |")
    printf("|    Enter 7 for Coming Soon                  |")
    printf("|    Enter 8 for Placement data fillup        |")
    printf("+---------------------------------------------+")

    choice = input()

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
    
    loginScreen()

    
