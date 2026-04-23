
def greet_friend(name):
    print("hello",name)
greet_friend("john")
greet_friend("jack")
greet_friend("jane")
friend_list={"john","jack","jane"}
for friend in friend_list:
  greet_friend(friend)
  def add_number(num1,num2):
     result=num1+num2
     return(result)
  result=add_number(10,5)
  print(result)
  result=add_number(50,100)
  print(result)
  def add_multiply(a, b):
    result1 = a + b
    result2 = a * b
    return result1, result2

r1, r2 = add_multiply(5, 20)

print(r1)
print(r2)
def calculate_tax(income,tax):
   totaltax=income*tax
   return totaltax
t1=calculate_tax(100000,0.02)
print(t1)
t2=calculate_tax(20000015,0.3)
print(t2)
t3=calculate_tax(50000,0.2)
print(t3)
def compound_interest(P, T, R):
    if R < 0 or R > 1:
        print("Please enter a decimal number between 0 and 1")
        return None

    if T < 0:
        print("Please enter a positive number of years")
        return None

    amount = P

    for year in range(1, T + 1):
        amount = amount + amount * R
        earned = amount - P
        print("The total amount of money earned by the investment in year", year, "is", earned, "£")

    return int(amount)


r = compound_interest(10000, 5, 0.2)
print("Final investment value:", r)
r= compound_interest (1000,5,0.03)
print("final investment:",r)
favourite_colour="blue"
print("my favourite colour is",favourite_colour)
number1 = 5  
number2 = 3  
result = number1 + number2  
print("The sum is:", result) 
fruits = ["apple", "banana", "cherry"]  
print(fruits[1]) 
time = 11  
if time < 12: 
   print("Good morning!") 

   