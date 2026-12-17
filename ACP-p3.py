
# Check Probability Program

p = float(input("Enter the probability: "))

if p < 0 or p > 1:
    print("Invalid Probability!")
elif p == 0:
    print("Impossible Event")
elif p == 1:
    print("Certain Event")
else:
    print("Valid Probability")
    print("Probability =", p)
