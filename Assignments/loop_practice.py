#loops using List
students=["Minisha","Sri","Supriya","Harshali"]
for student in students:
    print(student)
#loops using list with if condition  
sales=[20000,40000,80000,2000,18000]
for target in sales:
    if target >= 35000:
        print(target)
        
#using int and string on in one list
employees=[161,"Khushi","Harsh",137,149]
for emp in employees:
    print(emp)

#loops using Tuple
names=("Minisha","Sri","Supriya","Harshali")
for name in names:
    print(name)
    
#loops using Set
prices={100.00,400.02,300.05,100.00,500,300.05}
for cost in prices:
    print(cost)
    
#loops using Dictionary
sale = {
    "product": "Laptop",
    "price": 55000.50,
    "quantity": 2,
    "city": "Hyderabad"
}
for details in sale:
    print(details)
    
#loops using string
word= "python"
for i in word:
    print(i)
    
#CALCULATING TOTAL USING LOOP
price = [20000, 15000, 30000, 25000]
total=0
for values in price:
    total= total+ values
    
print("Total price:",total)

#COUNTING VALUES USING LOOP
roll_nos=[161,149,137,152,120]
count=0
for value in roll_nos:
    if value >= 150:
        count= count+1
        
print("Highest Roll No's:",count)
    
#USING RANGE()
for numbers in range(7):
    print(numbers)
    
for i in range(5):
    print("Product",i)
    
#range(start, stop)
for numbers in range(2,5):
    print(numbers)

for i in range(3,11):
    print(i)
    
#BREAK
names=["Minisha","Harsha","Naina","Amru"]
for name in names:
    if name=="Harsha":
        print("Name Found")
        break
    print(name)
    
#CONTINUE
names=["Minisha","Harsha","Amru","Naina"]
for name in names:
    if name=="Amru":
        continue
    print(name)
    