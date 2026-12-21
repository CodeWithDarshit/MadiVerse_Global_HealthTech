
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

temperature = 37.2

result = celsius_to_fahrenheit(temperature)

print("Celsius:", temperature)
print("Fahrenheit:", result)

assert abs(result - 98.96) < 0.000001

print("Unit conversion test passed!")