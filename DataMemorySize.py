import sys

Value = (int(input("Enter the Value:  ")))

print("Data Type: ", type(Value))
print("Memory Address: ", id(Value))
print("Size in Bytes: ", sys.getsizeof(Value))