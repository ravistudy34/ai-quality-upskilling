
from billing import (
    calculate_expected_bill,
    calculate_billing_difference,
    determine_billing_status
)

# TC01
assert calculate_expected_bill(80, 15, 10) == 75 
print("TC01 passed")
# TC02
assert calculate_expected_bill(100, 0, 0) == 100
print("TC02 passed")
# TC03
assert calculate_expected_bill(100, 100, 0) == 0
print("TC03 passed")
# TC04
assert calculate_billing_difference(75,85) == 10
print("TC04 passed")
# TC05
assert calculate_billing_difference(85,85) == 0
print("TC05 passed")
# TC06
assert calculate_billing_difference(85,75) == -10
print("TC06 passed")
# TC07
assert determine_billing_status(10) == "Overcharged"
print("TC07 passed")
# TC08
assert determine_billing_status(0) == "Correct"
print("TC08 passed")
# TC09
assert determine_billing_status(-10) == "Undercharged"
print("TC09 passed")