def compute_discount (price, discount_percentage):
    return (price * discount_percentage/100)

def main():
    price = float(input("Enter price: "))
    discount_percentage = float(input("Enter discount percentage: "))
    result = compute_discount(price, discount_percentage)
    print(f"The discount is {result:.2f} euros")

main()