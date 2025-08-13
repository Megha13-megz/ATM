from datetime import datetime
PIN=1234
balance=10000
Transactions=[]
while True:
    print('Welcome to SBI')
    print('Insert your Atm card ')
    inserted=int(input('1-Yes,0-No'))
    if inserted==1:
        user_pin=int(input('Enter your pin:'))
        if user_pin==PIN:
            print('''
                  available Languages:
                  1.English
                  2.Hindi
                  ''')
            languages=int(input('select any one of the languyages above:'))
            print('''
                  1.Deposite
                  2.Withdrawal
                  3.Balance check/Mini statement
                  4.PIN Change
                  ''')
            option=int(input('select any one of the options above:'))
            if option==1:
                  amount=int(input('Feed the cash'))
                  if amount%100==0:
                      print('Cash has been accepted')
                      balance+=amount
                      Transactions.append(amount)
                  else:
                      print('Invalid cash or Feed only multiple of Hundred')
            elif option==2:
                amount=int(input('Enter the amount:'))
                if amount<balance and amount%100==0:
                    print('Collect the cash')
                    balance-=amount
                    Transactions.append(-amount)
                else:
                    print('No Balance/cash is not available')
            elif option == 3:
                now = datetime.now()
                date_today = now.strftime("%d-%m-%Y")
                time_now = now.strftime("%I:%M %p")
                print(f'''
                                    State Bank of India
                Date: {date_today}                        Time: {time_now}
                Transactions:
                Balance: {balance}
                      ''')
                for Transaction in Transactions:
                    print(Transaction)
            elif option==4:
                 old_pin=int(input('Enter your old pin'))
                 if old_pin==PIN:
                     new_pin=int(input('Enter your new pin'))
                     PIN=new_pin
                 else:
                     print('Invalid PIN/Try agai:')
            else:
                 print("you've selected invalid option")
