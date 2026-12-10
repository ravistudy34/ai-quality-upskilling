customers = [
    {"id":"C1001","base_plan":80,"discount":15,"addtl_charge":10,"act_bill":85},
    {"id":"C1002","base_plan":100,"discount":20,"addtl_charge":5,"act_bill":85},
    {"id":"C1003","base_plan":90,"discount":10,"addtl_charge":5,"act_bill":75},
]

print(customers)
print(customers[0])
for cust in customers:
    if cust.get("id") == "C1002":
        print("second customer id is :", cust.get("id"))
    if cust.get("id") == "C1003":
        print("Third customer actual bill is :", cust.get("act_bill"))

print("Total customers:", len(customers))