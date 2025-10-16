# Class: CSE 1321L
# Section: B02
# Term: 202508
# Instructor: Sriya Alluri
# Name: Nicholas James Bock
# Assignment#: 1B

print("[Electrical Energy Consumption Calculator]")
volts = float(input("Enter the voltage (in volts) : "))
resistance = float(input("Enter the resistance (in ohms) : "))
time_used = float(input("Enter the time the device was used (in hours) : "))

temp1 = volts**2 * time_used
temp2 = resistance * 1000
temp3 = round(temp1/temp2,2)


print(f"The device consumed", temp3, "kWh of energy.")

