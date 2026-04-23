age=19
age_group="child"
if age >18:
    age_group="adult"
    print(f"i am a {age_group}")


age=12
age_group="child"
if age>18:
    age_group="adult"
else :
    print(f"you are a {age_group}person")
    print(f"your are a {age_group}")
age=70
age_group="old"
if age<70:
    age_group="matured"
    age>70
    age_group="old"
else:
    print(f"you are {age_group} person")
wind_speed=30
if wind_speed<10:
    print("its a mild day")
else:
    print(" its a windy day")


wind_speed=50
if wind_speed > 30:
    print("its a stromy day")
else:
    print("its a mild day")
    
wind_speed=10
if wind_speed<5:
    print("its a mild day")
    
else:
    print("its a good day")
grade=55
if grade>60:
    print("you are pass")
elif grade<60:
    print("you are fail")
elif grade>70:
    print("you are good pass")
else:
    print("you are excellent")
temperatureT1=60
temperaturet2=50
if temperatureT1==temperaturet2:
    print("temperature are equal")
elif temperatureT1>temperaturet2:
    print("t1 is greater than t2")
elif temperatureT1<temperaturet2:
    print("t1 is smaller than t2")
else :
    print("t1 is not equap to t2")
city_list=["glasgow","london","edinburgh"]

print(city_list)
print(city_list[0])
print(city_list[-1])
print(city_list[0:2])
city_list.append("kathmandu")
print(city_list)
city_list.append("manchester")
print(city_list)
city_list[2]="birmingham"
print(city_list)
city_list[1]="pokhara"
print(city_list)
colour_list=["pink","blue","gray"]
print(colour_list)
print(colour_list[1])
colour_list[0]="yellow"
print(colour_list)
print(len(colour_list))
colour_list=["pink","blue","gray"]
if colour_list==["red"]:
    print("red is in the list")
else:
    print("red is not in the list")
colour_list=["pink","blue","gray"]
if colour_list==["blue"]:
    print("it is on the list")
else:
    print("it is not in the list")
if "blue" in colour_list:
    print("it is on the list")
if "red" in colour_list:
    print("red is in the list")
else:
    print("Red is not in the list")
colour_list=["pink","blue","gray"]
print(colour_list[0:2]) 
i=0
while i<=5:
    print(i)
    i+= 1
i=0
while i<5:
    print(i)
    i=i+1
for city in city_list:
    print(city)
for i in range(5):
    print(i)
for i in range(6):
    print(i)
for i in range(5):
   if i==2:
    break
   print(i)
for i in range (5):
    if i==2:
        continue
    print(i)
numbers=[1,2,3,4,5,6,7,8,9,10]
for num in numbers:
    if num %2==0:
         print(num)
sum_of_squares=0
for i in range(1,6):
    sum_of_squares+=i**2
    print(sum_of_squares)
countdown=10
while countdown >= 1:
    print(countdown)
    countdown-=1
user_input=input("enter something")
print("you entered :",user_input)
age=input("how old are you")
age=int(age)
next_year=age+1
print("you will be next year",next_year)    
user_age=int(input("how old are you"))23

if user_age<18:
    print("you are a minor")
elif user_age<=65:
    print("you are adult")
else:
    print("you are senior citizen")


   


