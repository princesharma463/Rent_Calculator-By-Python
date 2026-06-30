#RENT CALCULATOR IN PYTHON
"""1.RENT
   2.FOOD
   3.ELECTRICITY
   """
   #Total rent between roommates
   #electricity between roommates (charges per unit)
   #Total food between roommates

'''rent = int(input("ENTER YOUR ROOM/FLAT RENT:"))
food = int(input("ENTER TOTAL AMOUNT OF FOOD: "))
electricity = int(input("ENTER TOTAL AMOUNTBOF ELECTRICITY YOU USED:"))
cpu = int(input("ENTER THE CHARGE PER UNIT:")) #CPU=CHARGE PER UNIT
persons = int(input("ENTER THE NUMBER OF PERSONS LIVING IN RENTAL ROOM:"))

total_electricity_bill = electricity * cpu

total_bill = (rent+food+total_electricity_bill)/2

print("EACH PERSON WILL PAY",total_bill)'''

rent = int(input("ENTER YOUR ROOM/FLAT RENT: "))
food = int(input("ENTER TOTAL AMOUNT OF FOOD: "))
electricity = int(input("ENTER TOTAL AMOUNT OF ELECTRICITY YOU USED: "))
cost_per_unit = int(input("ENTER THE CHARGE PER UNIT: "))
persons = int(input("ENTER TOTAL NUMBER OF PERSONS LIVING IN RENTAL ROOM: "))

total_electricity_bill = electricity * cost_per_unit

total_bill = (rent + food + total_electricity_bill)/persons
print("EACH PERSON WILL PAY ",total_bill)

