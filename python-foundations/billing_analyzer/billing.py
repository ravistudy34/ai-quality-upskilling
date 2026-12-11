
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

    