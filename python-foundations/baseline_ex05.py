

def calculate_expected_bill(base_plan, discount, addtl_charge):
    expected_bill = base_plan + addtl_charge - discount
    return expected_bill

exp_bill = calculate_expected_bill(80,15,10)
print("Customer 1 expected bill is :", exp_bill)

exp_bill = calculate_expected_bill(100,20,5)
print("Customer 2 expected bill is :", exp_bill)

exp_bill = calculate_expected_bill(90,10,5)
print("Customer 3 expected bill is :", exp_bill)