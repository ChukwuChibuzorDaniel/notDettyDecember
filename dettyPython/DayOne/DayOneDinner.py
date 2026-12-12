
print(
        ''' 
                            Welcome to Iya Mariam Pizza!
            PIZZA TYPE          NUMBER OF SLICES            PRICE PER BOX
        1.  Sapa Size                  4                        N2,500
        2.  Small Money                6                        N2,900
        3.  Big boys                   8                        N4,000
        4.  Odogwu                     12                       N5,200
        
        We are here to deliver quality pizza!
        Input the details below to view your budget plan.
        '''
)


print("\n")
number_of_guests = input("How many guests are you expecting? ")
if number_of_guests.isdigit():
    number_of_guests=int(number_of_guests)
    pizza_type=input("Choose your preferred PIZZA TYPE: ")
    print("\n")
        
    match pizza_type:
        case "1":
            
            number_of_slices = 4
            price_per_box=2500.0
            if number_of_guests%number_of_slices==0:
                number_of_boxes_needed = number_of_guests//number_of_slices
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of SAPA SIZE pizza")
                print(f"{number_of_boxes_needed} boxes of SAPA SIZE costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")
            else:
                number_of_boxes_needed = (number_of_guests//number_of_slices)+1
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of SAPA SIZE pizza")
                print(f"{number_of_boxes_needed} boxes of SAPA SIZE costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")
                
        case "2":
            
            number_of_slices = 6
            price_per_box=2900.0
            if number_of_guests%number_of_slices==0:
                number_of_boxes_needed = number_of_guests//number_of_slices
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of SMALL MONEY pizza")
                print(f"{number_of_boxes_needed} boxes of SMALL MONEY costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")
            else:
                number_of_boxes_needed = (number_of_guests//number_of_slices)+1
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of SMALL MONEY pizza")
                print(f"{number_of_boxes_needed} boxes of SMALL MONEY costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")
        case "3":
            
            number_of_slices = 8
            price_per_box=4000.0
            if number_of_guests%number_of_slices==0:
                number_of_boxes_needed = number_of_guests//number_of_slices
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of BIG BOYS pizza")
                print(f"{number_of_boxes_needed} boxes of BIG BOYS costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")
            else:
                number_of_boxes_needed = (number_of_guests//number_of_slices)+1
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of BIG BOYS pizza")
                print(f"{number_of_boxes_needed} boxes of BIG BOYS costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")
        case "4":
            
            number_of_slices = 12
            price_per_box=5200.0
            if number_of_guests%number_of_slices==0:
                number_of_boxes_needed = number_of_guests//number_of_slices
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of ODOGWU pizza")
                print(f"{number_of_boxes_needed} boxes of ODOGWU costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")
            else:
                number_of_boxes_needed = (number_of_guests//number_of_slices)+1
                left_over_slices = (number_of_slices * number_of_boxes_needed) - number_of_guests
                amount = price_per_box * number_of_boxes_needed
                print(f"To serve {number_of_guests} guests, you need to buy {number_of_boxes_needed} boxes of ODOGWU pizza")
                print(f"{number_of_boxes_needed} boxes of ODOGWU costs N{amount:,.2f}")
                if left_over_slices < 0:
                    print(f"You will need extra {-1*left_over_slices} slice(s) for your guests")
                elif left_over_slices == 0:
                    print("There will be no left over slices")
                else:
                    print(f"You will have an excess of {left_over_slices} slice(s)")

        case _:
            print("Not in Menu. Kindly go through the menu list")
        
else:
    print("Invalid Input")
    
    

def calculate_riders_wage(percentage_success, successful_deliveries):
    base_pay=5000.00
    match percentage_success_match:
        case p if percentage_success_match < 5:
            daily_pay = 160*successful_deliveries + base_pay
        case p if percentage_success_match < 6:
            daily_pay = 200*successful_deliveries + base_pay
        case p if percentage_success_match < 7:
            daily_pay = 250*successful_deliveries + base_pay
        case p if percentage_success_match>=7:
            daily_pay = 500*successful_deliveries + base_pay
    
    return daily_pay
    




key="1"
while key!="0":
    key=input("Enter 0 to move to BTS Logistics Portal: ")
print(
            ''''
                      Welcome To Back To Sender (BTS) Logistics!
        COLLECTION RATE             AMOUNT PER PARCEL                 BASE PAY
            <50%                            160                         5000
            50-59%                          200                         5000
            60-69%                          250                         5000
            >=70%                           500                         5000
            
            
            Dear Rider, at BTS, we deliver speed and safe!
                                                                                '''
                                                                                )
total_deliveries=input("Enter the total number of deliveries assigned to a rider: ")
successful_deliveries=input("Enter the number of successful deliveries: ")
if total_deliveries.isdigit() and successful_deliveries.isdigit():
    total_deliveries=int(total_deliveries)
    successful_deliveries=int(successful_deliveries)
    if total_deliveries < successful_deliveries:
        print("You entered a wrong value!")
    else:
        percentage_success=(successful_deliveries/total_deliveries)*100
        percentage_success_match= percentage_success/10
    
        riders_wage_per_day=calculate_riders_wage(percentage_success, successful_deliveries)
        print(f"The rider's wage for the day is: N{riders_wage_per_day:,.2f}") 
    
else:
    print("Invalid Input")
        
