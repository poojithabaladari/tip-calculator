# Tip Calculator Program

# Step 1: Get the total bill amount from the user
total_bill = float(input("Enter the total bill amount: $"))

# Step 2: Get the percentage of the tip (e.g., 15%, 20%, etc.)
tip_percentage = float(input("Enter the tip percentage (e.g., 15 for 15%): "))

# Step 3: Calculate the tip amount
tip_amount = (tip_percentage / 100) * total_bill

# Step 4: Calculate the total amount (bill + tip)
total_amount = total_bill + tip_amount

# Step 5: Display the tip and total amount to the user
print(f"\nTip Amount: ${tip_amount:.2f}")
print(f"Total Amount (Bill + Tip): ${total_amount:.2f}") 