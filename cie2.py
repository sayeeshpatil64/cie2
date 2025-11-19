import sys

print("----- Student Fee Status Report -----")

if len(sys.argv) == 5:
    name = sys.argv[1]
    branch = sys.argv[2]
    fees_paid = float(sys.argv[3])
    balance = float(sys.argv[4])
else:
    
    print("Using default student details...\n")
    name = "sayeesh"
    branch = "bca"
    fees_paid = 90000
    balance = 0

print(f"Student Name : {name}")
print(f"Branch       : {branch}")
print(f"Fees Paid    : {fees_paid}")
print(f"Balance      : {balance}")

if balance == 0:
    print("Status       : All fees cleared")
else:
    print("Status       : Pending fees")

print("-------------------------------------")
