def convert_data(data):
    return [list(data), tuple(data), set(data)]

print("Enter the things you want to make into list, tuple, and set (separated by space):")
data = input().split()

converted = convert_data(data)

print("Converted result:")
print(f"List:  {converted[0]}")
print(f"Tuple: {converted[1]}")
print(f"Set:   {converted[2]}")