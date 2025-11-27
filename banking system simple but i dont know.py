from pyfiglet import figlet_format
from termcolor import colored
import time,sys



text = "   B a n k   T e l l e r "

fig = figlet_format(text, font = "big")
colored_fig = colored(fig,color = "red")

joined = "\n".join(line.center(100)for line in colored_fig.split("\n"))

print(joined)
print("-----------------------------------")
print("welcome to the bank teller system!")
print("-----------------------------------\n")
balance =0
while True:   
    print("(1) Deposit")
    print("(2) Withdraw")
    print("(3) Check Balance")
    print("(4) Exit")
    
    
   
    choice = input("\nPlease select an option (1-4) : ")
    print()
    print("------------------------------------")

    if choice == "1":
        print("please wait for a moment", end="\n")
        spinner = ["/","-","\\","|"]
        for i in range(10):
            sys.stdout.write(spinner[i%4])
            sys.stdout.flush()
            time.sleep(0.5)
            sys.stdout.write("\b") 
            
        amount = float(input("Enter the amount you want to deposit! : "))
        
        if amount > 0:

            balance += amount
            print("please wait for a moment", end="\n")
            spinner = ["/","-","\\","|"]
            for i in range(10):
                sys.stdout.write(spinner[i%4])
                sys.stdout.flush()
                time.sleep(0.5)
                sys.stdout.write("\b") 
            print("------------------------------------")
            print(f"Successfully deposited {amount}")
            print("------------------------------------")
            print(f"Your new balance is {balance}.")
            print("------------------------------------\n")
        else:
            print("Deposit amount must be positive.")
            amount = float(input("Enter the amount you want to deposit! : "))
            
            balance += amount
            print("please wait for a moment", end="\n")
            spinner = ["/","-","\\","|"]
            for i in range(10):
                sys.stdout.write(spinner[i%4])
                sys.stdout.flush()
                time.sleep(0.5)
                sys.stdout.write("\b") 
            
            print("------------------------------------")
            print(f"Successfully deposited {amount}")
            print("------------------------------------")
            print(f"Your new balance is {balance}.")
            print("------------------------------------\n")
            
    elif choice == "2":
        print("please wait for a moment", end="\n")
        spinner = ["/","-","\\","|"]
        for i in range(10):
            sys.stdout.write(spinner[i%4])
            sys.stdout.flush()
            time.sleep(0.5)
            sys.stdout.write("\b") 
            
        amount = float(input("Enter the amount you want to withdraw! : "))
            
        if amount > balance:
             print("please wait for a moment", end="\n")
             spinner = ["/","-","\\","|"]
             for i in range(10):
                sys.stdout.write(spinner[i%4])
                sys.stdout.flush()
                time.sleep(0.5)
                sys.stdout.write("\b") 
             print("Insufficient funds. ")
        else:
            balance -= amount
            print("please wait for a moment", end="\n")
            spinner = ["/","-","\\","|"]
            for i in range(10):
                sys.stdout.write(spinner[i%4])
                sys.stdout.flush()
                time.sleep(0.5)
                sys.stdout.write("\b") 
            print("------------------------------------")
            print(f"Successfully withdrew {amount}")
            print("------------------------------------")
          
       
    elif choice == "3":
        print("checking your balance", end="\n")
        spinner = ["/","-","\\","|"]
        for i in range(10):
            sys.stdout.write(spinner[i%4])
            sys.stdout.flush()
            time.sleep(0.5)
            sys.stdout.write("\b") 
            
          
        print("------------------------------------")
        print(f"Your current balance is {balance}.") 
        print("------------------------------------") 
      
    elif choice == "4":
        text = "   THANK YOU FOR USING OUR SERVICE.   "

        fig = colored(figlet_format(text,font = "smblock"), "green",attrs=["bold"])
        print(fig)
        break
    else:
        print("invalid choice, please try again.")
