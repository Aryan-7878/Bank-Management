import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exist")
    except Exception as err:
        print(f"An error occurred as {err}")

    @classmethod
    def __update(cls):
        try:
            with open(cls.database,'w') as fs:
                fs.write(json.dumps(Bank.data))
        except Exception as err:
            print(f"An error occurred as {err}")

    @classmethod
    def __accountgenerate(cls):
        alphabets = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alphabets + num + spchar
        random.shuffle(id)
        return "".join(id)

    def createaccount(self):
        info = {
            "name": input("Tell your Name :- "),
            "age": int(input("Tell your Age :- ")),
            "email": input("Tell your Email :- "),
            "pin": int(input("Tell your 4 number pin :- ")),
            "accountNo.": Bank.__accountgenerate(),
            "balance": 0
        }
        if info['age'] < 18 and len(str(info['pin'])) != 4:
            print("Sorry you cannot create an account")
        else:
            print("account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note down your account number")

            Bank.data.append(info)

            Bank.__update()

    def depositmoney(self):
        accnumber = input("Tell your Account Number :- ")
        pin = int(input("Tell your Pin :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("Sorry No data found")
        else:
            amount = int(input("How much you want to deposit :- "))
            if amount > 10000 or amount < 0 :
                print("Sorry the amount is too much you can deposit below 10000")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("Amount Deposited Successfully")

    def withdrawmoney(self):
        accnumber = input("Tell your Account Number :- ")
        pin = int(input("Tell your Pin :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("Sorry No data found")
        else:
            amount = int(input("How much you want to Withdraw :- "))
            if userdata[0]['balance'] < amount:
                print("Sorry insufficient money")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount Withdrew Successfully")

    def showdetails(self):
        accnumber = input("Tell your Account Number :- ")
        pin = int(input("Tell your Pin :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        print("Your Information are \n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        accnumber = input("Tell your Account Number :- ")
        pin = int(input("Tell your Pin :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("No such data find")
        else:
            print("You cannot change your age and account number")
            print("Fill the details for change or leave it empty if no change")

            newdata = {
                "name": input("Tell your New Name or press Enter to skip"),
                "email": input("Tell your New Email or press Enter to skip"),
                "pin": input("Tell your New Pin or press Enter to skip"),
            }

            if newdata["name"] == "":
                newdata["name"] = userdata[0]['name']
            if newdata["email"] == "":
                newdata["email"] = userdata[0]['email']
            if newdata["name"] == "":
                newdata["pin"] = userdata[0]['pin']

            newdata['age'] = userdata[0]['age']
            newdata['accountNo.'] = userdata[0]['accountNo.']
            newdata['balance'] = userdata[0]['balance']

            if type(newdata['pin']) == str:
                newdata['pin'] = int(newdata['pin'])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update()
            print("Details Updated Successfully")

    def delete(self):
        accnumber = input("Tell your Account Number :- ")
        pin = int(input("Tell your Pin :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("Sorry no such data exist")
        else:
            check = input("press Y if you actually want to delete the Account or N")
            if check == 'n' or check == "N":
                print("Bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account Deleted Successfully")
                Bank.__update()


            

user = Bank()

print("press 1 for Creating an account")
print("press 2 for Depositing the money in bank")
print("press 3 for Withdrawing the money")
print("press 4 for Details")
print("press 5 for Updating the details")
print("press 6 for Deleting your account")

check = int(input("Tell your response :- "))

if check == 1:
    user.createaccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.delete()