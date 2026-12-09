# Question 4
# A retail point-of-sale application calculates discounteditem prices during promotional sales. Write a Python function that accepts an original item price and a discount deduction amount, computes the final sale price, returns the value instead of printing it inside the function, and uses that returned value in a subsequent calculation to add a 500 delivery charge before displaying the final invoice total.a

#                         Solution:



def calculate_discounted_price(original_price, discount):
    final_price = original_price - discount
    return final_price


# Calculate discounted item price
discountedPrice = calculate_discounted_price(10000, 2000)

# Add delivery charge
deliveryCharge = 500
invoiceTotal = discountedPrice + deliveryCharge

# Display invoice
print("Original Price: ₦", 10000)
print("Discount: ₦", 2000)
print("Discounted Price: ₦", discountedPrice)
print("Delivery Charge: ₦", deliveryCharge)
print("Final Invoice Total: ₦", invoiceTotal)
