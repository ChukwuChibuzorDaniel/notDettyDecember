def speak_love(timmy, sarah):
    if timmy%2==0 and sarah%2!=0:
        result = "TRUE"
    elif timmy%2!=0 and sarah%2==0:
        result = "TRUE"
    else:
        result = "FALSE"
    return result
    

timmy = input("Hello Timmy, how many petals are on the flower you picked? ")
print("\n")
sarah = input("Dear Sarah, how many petals are on the flower you picked? ")

if timmy.isdigit() and sarah.isdigit():
    timmy=int(timmy)
    sarah=int(sarah)
    outcome=speak_love(timmy,sarah)
    print("\n")
    print("Moment of truth...")
    print("Are we truly in love?")
    print("\n")
    reveal=input("Press any key to discover truth... ")
    print(outcome)
    
else:
    print("Lovers, one of you is scared. Relax...Try again.")
