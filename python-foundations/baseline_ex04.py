customers = [
    {
        "id": "C1001",
        "base_plan": 80,
        "discount": 15,
        "addtl_charge": 10,
        "act_bill": 85
    },
    {
        "id": "C1002",
        "base_plan": 100,
        "discount": 20,
        "addtl_charge": 5,
        "act_bill": 85
    },
    {
        "id": "C1003",
        "base_plan": 90,
        "discount": 10,
        "addtl_charge": 5,
        "act_bill": 75
    }
]
discr_count = 0
overcharged_discr_value = 0
undercharged_discr_value = 0

print(f"{'Customer':<12}{'Expected':<10}{'Acutal':<10}{'Difference':<12}{'Status':<8}")
      
for cust in customers:
    expected_bill = cust.get("base_plan") + cust.get("addtl_charge") - cust.get("discount")
    bill_diff = expected_bill - cust.get("act_bill")
    if bill_diff == 0:
        bill_status = "correct"
    elif bill_diff > 0:
        bill_status = "Undercharged"
        discr_count+=1
        undercharged_discr_value+= bill_diff
    else:
        bill_status = "Overcharged"
        discr_count+=1
        overcharged_discr_value+= bill_diff
    print(f"{cust['id']:<12}{expected_bill:<10}{cust['act_bill']:<10}{bill_diff:<12}{bill_status:<8}")

billing_accuracy_percent = ((len(customers) - discr_count) / len(customers)) * 100

print("-" *52)
print(f"{'Total Customers':<20}{'Customers with discrepancies':<12}")
print(f"{len(customers):<20}{discr_count:<12}")

print(f"{'Total Overcharged':<20}{'Total Undercharged':<12}")
print(f"${abs(overcharged_discr_value):<20}${undercharged_discr_value:<12}")

print("-" *52)
print(f"{'Billing Accuracy':<20}")
print(f"{billing_accuracy_percent:.2f}%") 
