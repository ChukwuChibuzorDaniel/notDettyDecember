
def display_asterisks():
    asterisk = []
    key=0
    while key!="22":
        
        number = input("Enter an integer between 1 and 15: ")
        if number.isdigit():
            number = int(number)
            if 1<number<15:
                asterisk.append(number)       
            else:
                print(f"{number} is OUT OF RANGE!\n")
        else:
            print(f"{number} is NOT valid!\n")
        key = input("Enter any key to continue (22 to QUIT): ")
        print("\n")
        
        asterisk_collector = asterisk

    for index in range(len(asterisk_collector)):
        count = asterisk_collector[index]
        print(count * "*")

    print("\n")    
    print("BYE")


display_asterisks()

