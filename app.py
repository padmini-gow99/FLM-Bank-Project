from service.user_service import *
from service.banner_printing import *
from service.banking_service import *
import time
import os  # Import os to handle file paths

# code to print FLB Bank banner
try:
    # Construct absolute path to banner.txt in the parent folder
     #banner_path = os.path.join(os.path.dirname(r"C:\Users\padhu\Downloads\FLM Bank\FLM Bank\FLM_Banking\com\Banner.txt"), "../banner.txt")
    banner_path = os.path.abspath(
    os.path.join(os.path.dirname(r"C:\Users\padhu\Downloads\FLM_Bank_Updated\FLM Bank\FLM_Banking\com\Banner.txt"), "Banner.txt")

)
    print("printing banner path", banner_path)
    bannerPrinting(banner_path)  # Pass the path to the function
except Exception as e:
    print("[-] Banner Loading Failed...", e)


# displaying choice table
while True:
    print()
    print("Enter 1 to Register")
    print("Enter 2 to Login")
    print("Enter 3 to Forgot Password")
    print("Enter 4 to Exit")
    print()

    userChoice = int(input())

    if userChoice == 1:
        print("[+] Account Creation in process....\n")
        time.sleep(2)

        # Function Responsible to create a account is called.
        ca = CreateAccount()
        ca.accountCreation()

        continue

    elif userChoice == 2:
        print()
        user_mail = input("Username(Email): ")
          
        if login(user_mail) == False:
            print("login")
            print("[-] Login Failed....")
            print()
            continue
        else:
            while True:
                print("[+] Please select operation to perform from below menu...")
                print()
                print("Enter 1 to Display Balance.")
                print('Enter 2 to Deposit Money.')
                print("Enter 3 to Withdraw Money.")
                print("Enter 4 to Transfer Money.")
                print("Enter 5 to Print Transaction History.")
                print("Enter 6 to Log Out.")
                print()

                userChoice = int(input())

                if userChoice == 1:
                    print()
                    if displayBalance(user_mail):
                        pass
                    else:
                        print("[-] Problem in Displaying Balance... ")
                        print()

                elif userChoice == 2:
                    print()
                    try:
                        depositAmount = int(input("[+] Enter Amount to Deposit: "))
                        print()
                    except:
                        print("[-] Enter Valid Amount..")
                        print()
                        continue

                    if depositMoney(user_mail, depositAmount):
                        print("[+] Deposit Successful...")
                        print()
                        continue
                    else:
                        print("[-] Deposit Unsuccessful...")
                        print()
                        continue

                elif userChoice == 3:
                    print()
                    try:
                        withdrawlAmount = int(input("[+] Enter Withdrawl Amont: "))
                        print()
                    except:
                        print("[-] Enter Valid Amount..")
                        print()
                        continue

                    if withdrawlMoney(user_mail, withdrawlAmount):
                        print('[+] Money withdrawl Successfull..')
                        print()
                        continue
                    else:
                        print("[-] Withdrawl Unsuccessfull..")
                        print()
                        continue

                elif userChoice == 4:
                    print()
                    try:
                        transferAmount = int(input("Enter Amount to be Transfered: "))
                        print()
                    except:
                        print("[-] Enter Valid Amount..")
                        continue

                    if transferMoney(user_mail, transferAmount):
                        print("[+] Money Transfer Successfull..")
                        print()
                        continue
                    else:
                        print("[-] Money Transfer Unsuccessfull..")
                        print()
                        continue

                elif userChoice == 5:
                    print()
                    if transactionHistory(user_mail):
                        continue
                    else:
                        print("[-] Printing Transaction History Failed...")
                        print()
                        continue

                elif userChoice == 6:
                    break

    elif userChoice == 3:
        if forgotPassword():
            print('[+] Password Reset Succesfull.. ')
            print()
            continue
        else:
            print('[+] Password Reset UnSuccesfull.. ')
            print()
            continue

    elif userChoice == 4:
        exit_banner_printing()
        print()
        print("[+] Thank You for using FLM Bank, See you soon..")
        quit()

