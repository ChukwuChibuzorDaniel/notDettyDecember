
''' 
non_prime_numbers=[]
number = input("Enter a number: ")
if number.isdigit():
    number = int(number)
    if number ==1 or number==0:
        print(f"{number} is not a prime number\n")
        quit()
    elif number==2:
         print(f"{number} is a prime number\n")
    for index_one in range(1, number+1):
        for index_two in range(2, index_one):
            if index_one%index_two==0 and index_one!=index_two:
                non_prime_numbers.append(index_one)
                break

else:
    print("Invalid Input!")
    quit()


for index_three in range(2, number):
    if number%index_three==0:
        print(f"{number} is NOT a prime number\n")
        break
    else:
        print(f"{number} is  a prime number\n")
        break
print(f"Prime numbers from 1 - {number} are: ")
counter=1
for index_four in range(2, number+1):
    if index_four not in non_prime_numbers:
        print(f"({counter}.) {index_four}")
        counter+=1



key=1
while(key!=0):
    guess = input("guess a number: ")
    
    if guess.isdigit():
        guess=int(guess)
        secret_number = 17
        if guess<secret_number:
            print("Your guess is too low")
        elif guess>secret_number:
            print("Your guess is too high")
        else:
            print("CORRECT!")
            quit()
        
    else:
         print("Invalid Input!")'''
         
    
key="#"
balance=1000
while(key!="0"):
    print("*******______________*******")
    print("ATM SIMULATION")
    print("Select 1: to check balance")
    print("Select 2: to deposit")
    print("Select 3: withdraw")
    print("Select 0: to exit")
    print("*******______________*******")
    print("\n")
    
    key=input("Select an option: ")
    
    if key=="1":
        print(f"Your current balance is N{balance}")
        key=input("Press any key to continue (0 to quit): ")
    elif key=="2":
        deposit_amount= input("Enter deposit amount: ")
        if deposit_amount.isdigit():
            deposit_amount=float(deposit_amount)
            balance+=deposit_amount
            print(f"N{deposit_amount} deposited successfully")
        else:
            print(f"{deposit_amount} is NOT a valid amount")
        key=input("Press any key to continue (0 to quit): ")
    elif key=="3":
        withdraw_amount= input("Enter the amount to withdraw: ")
        if withdraw_amount.isdigit():
            withdraw_amount=float(withdraw_amount)
            if withdraw_amount>balance:
                print("INSUFFICIENT FUND!")
            else:
                balance-=withdraw_amount
                print(f"You have succesfully withdrawn N{withdraw_amount} from your account")
        else:
            print(f"{withdraw_amount} is NOT a valid amount")
        key=input("Press any key to continue (0 to quit): ")
         
print("Thank You For Banking With Us.")       
         
         
         
         
         

