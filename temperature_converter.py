print("welcome to the temperature converter")
celsius_input=float(input("Enter the temperature in degree celsius:"))
degree_f=(celsius_input*9/5)+32
degree_k=(celsius_input+273.15)
print(f"the celsius scale entered is{celsius_input} degree")
print(f"the converted degree fehrenheit is{degree_f}degree ")
print(f"the converted temperatue in kelvin is {degree_k}degree")