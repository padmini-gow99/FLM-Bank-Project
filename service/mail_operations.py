import time

import smtplib
from random import randint
from service.constants import *

def otp_gen():
    otp = randint(100000, 999999)
    return otp

# def sendMail():
#     senderMail = ''
#     password = ''
#     server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
#     server.login(senderMail, password)
#     return server,senderMail

# def otp_verification(otp):
#     user_otp = int(input("please Enter OTP to continue: "))
#
#     if user_otp == otp:
#         #print("OTP verified")
#         return True
#     else:
#         #print("OTP Incorrect")
#         return False



def mailOtpVerification(email):

    senderMail = SENDERMAIL
    password = MAILPASS
    print("password passed")
    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    print("smtp accepted")
    server.login(senderMail, password)
    print("sender mail,password accepted")

    otp = otp_gen()
    server.sendmail(senderMail,email,
                    "Welcome, to FLM Bank, Trust Above all.\n" + "your OTP number is :" + str(otp))
    
    server.quit()
    print()
    user_otp = int(input("please Enter OTP to continue: "))

    if user_otp == otp:
        #print("OTP Verified")
        return True
    else:
        #print("OTP Not Verified")
        return False



# email = input("Enter email:")
#mailOtpVerification('gourusaikumar789@gmail.com')
