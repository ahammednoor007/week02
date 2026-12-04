# Mission 1: Electricity Bill Calculator

name = input("Enter customer name: ")
units = int(input("Enter electricity units: "))

if units < 0:
    print("ইউনিট মাইনাস হতে পারে না")
else:
    # Find how many units belong to each slab.
    if units <= 75:
        slab1 = units
        slab2 = 0
        slab3 = 0
        slab4 = 0
    elif units <= 200:
        slab1 = 75
        slab2 = units - 75
        slab3 = 0
        slab4 = 0
    elif units <= 300:
        slab1 = 75
        slab2 = 125
        slab3 = units - 200
        slab4 = 0
    else:
        slab1 = 75
        slab2 = 125
        slab3 = 100
        slab4 = units - 300

    # Calculate the cost of each slab.
    cost1 = slab1 * 5
    cost2 = slab2 * 7
    cost3 = slab3 * 8
    cost4 = slab4 * 10

    electricity_cost = cost1 + cost2 + cost3 + cost4
    demand_charge = 50
    vat = (electricity_cost + demand_charge) * 0.05
    total_bill = electricity_cost + demand_charge + vat

    # Print the bill receipt.
    print("\n========== ELECTRICITY BILL ==========")
    print(f"Customer Name: {name}")
    print(f"Total Units: {units}")
    print("\n---------- Unit Calculation ----------")
    print(f"1-75 Units: {slab1} x 5 = Tk. {cost1:.2f}")
    print(f"76-200 Units: {slab2} x 7 = Tk. {cost2:.2f}")
    print(f"201-300 Units: {slab3} x 8 = Tk. {cost3:.2f}")
    print(f"Above 300 Units: {slab4} x 10 = Tk. {cost4:.2f}")
    print("--------------------------------------")
    print(f"Electricity Cost: Tk. {electricity_cost:.2f}")
    print(f"Demand Charge: Tk. {demand_charge:.2f}")
    print(f"VAT (5%): Tk. {vat:.2f}")
    print("--------------------------------------")
    print(f"Total Bill: Tk. {total_bill:.2f}")
    print("======================================")
