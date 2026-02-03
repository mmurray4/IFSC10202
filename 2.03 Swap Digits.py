Number = int(input("Enter a Number: "))
ones = Number % 10
tens = Number // 10
swapped = (ones * 10) + tens
print(f"Swapped Number: {swapped}")