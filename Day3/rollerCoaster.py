print("Welcome to Roller Coaster ride!")
height = float(input("Enter your height in cm: "))
if height < 120:
    print("Your height is below 120cm, so you are not allowed to ride.")
else:
    age = int(input("What is your age?: "))
    ticketBill = 0
    if age < 12:
        ticketBill += 5
    elif age < 18:
        ticketBill += 7
    elif age <= 44:
        ticketBill += 12
    want_photos = input("Do you want photos? Y for Yes and N for No: ")
    if want_photos == "N":
        print(f"Your total bill is: ${ticketBill}")
    elif want_photos == "Y" and 0 < age < 44:
        ticketBill += 3
        print(f"Your total bill is: ${ticketBill}")
    elif age <= 55 and want_photos == "Y" or want_photos == "No":
        ticketBill = 0
        print(f"Your total bill is: ${ticketBill}")