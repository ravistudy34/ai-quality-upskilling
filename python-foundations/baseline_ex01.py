base_monthly_plan = 80
promo_discount = 15
additional_service_charges = 10
actual_billed_amount = 85

expected_bill = base_monthly_plan - promo_discount + additional_service_charges
billing_diff = actual_billed_amount - expected_bill

print("Expected bill is", expected_bill)
print("Actual bill is", actual_billed_amount)
print("Bill difference : ", billing_diff)

if expected_bill == actual_billed_amount:
    print("Status: Billing is correct")
elif expected_bill < actual_billed_amount:
    print("Status: customer is overcharged")
else:
    print("Status: customer is undercharged")

