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
#customers =[]
discr_count = 0
overcharged_discr_value = 0
undercharged_discr_value = 0

def calculate_expected_bill(base_plan, discount, addtl_charge):
    expected_bill = base_plan + addtl_charge - discount
    return expected_bill

def calculate_billing_difference(exp_bill,act_bill):
    bill_diff=act_bill - exp_bill
    return bill_diff

def determine_billing_status(bill_diff):
    if bill_diff == 0:
        return "Correct"
    elif bill_diff > 0:
        return "Overcharged"
    else:
        return "Undercharged"
    

print(f"{'Customer':<12}{'Expected':<10}{'Actual':<10}{'Difference':<12}{'Status':<8}")
if not customers:
    print("no customer records to process")
    print("Billing accuracy: N/A")
else:
    for cust in customers:
        expected_bill = calculate_expected_bill(cust['base_plan'],cust['discount'],cust['addtl_charge'])
        bill_diff = calculate_billing_difference(expected_bill,cust['act_bill'])
        bill_status = determine_billing_status(bill_diff)

        if bill_status == "Overcharged":
            discr_count+=1
            overcharged_discr_value+= bill_diff
        elif bill_status == "Undercharged":
            discr_count+=1
            undercharged_discr_value+= abs(bill_diff)
        print(f"{cust['id']:<12}{expected_bill:<10}{cust['act_bill']:<10}{bill_diff:<12}{bill_status:<8}")

    billing_accuracy_percent = ((len(customers) - discr_count) / len(customers)) * 100
    print(f"Total customers :{len(customers)}")
    print(f"Customers with discrepancies:",discr_count)
    print(f"Total overcharged :${overcharged_discr_value}")
    print(f"Total undercharged :${undercharged_discr_value}")
    print(f"Billing accuracy: {billing_accuracy_percent:.2f}%")

