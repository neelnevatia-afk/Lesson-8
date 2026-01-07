c1=float(input("Enter your cycling speed: "))
c2=float(input("Enter your cycling speed: ")) 
c3=float(input("Enter your cycling speed: "))
avg_speed=(c1+c2+c3)/3
print("Your average cycling speed is:", avg_speed)
if avg_speed>c1:
    print("Cyclist 1 is riding lower than the average speed")
   
if avg_speed>c2:
    print("Cyclist 2 is riding lower than the average speed") 

if avg_speed>c3:
    print("Cyclist 3 is riding lower than the average speed")