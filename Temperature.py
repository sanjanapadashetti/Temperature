temp = float(input("Enter the temperature in °C: "))

# Check and display alert message
if temp < 15:
    print("Cold")
elif 15 <= temp <= 30:
    print("Normal")
else:
    print("Hot")
