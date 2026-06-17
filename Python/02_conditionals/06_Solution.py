# Distance = input("Enter the distance (in km):", )
# # Distance = 35
# if Distance < "2" :
#     Mode_of_Transportation = "Walk"
# elif Distance < "15":
#     Mode_of_Transportation ="Use Bike" 
# elif Distance >= "15":
#     Mode_of_Transportation = "Use Car"  
# print("Mode_of_Transportation:",Mode_of_Transportation)   
#
# 
# 
# 
# 
#         
     
# input() se jo value milti hai, wo string hoti hai. Aap 2  ko  apne input se compare kar rahe hain jo ki int hai , isliye math ki tarah kaam nahi ho raha. Aapko input se milne wali value ko integer me convert karna hoga, taki aap usse numbers ke tarah compare kar sakein. Aap is tarah se kar sakte hain:

# Distance = int(input("Enter the distance (in km): "))
# if Distance < 2:
#     Mode_of_Transportation = "Walk"
# elif Distance < 15:
#     Mode_of_Transportation = "Use Bike"
# else:
#     Mode_of_Transportation = "Use Car"





Distance = 35
if Distance < 2:
    Mode_of_Transportation = "Walk"
elif Distance < 15:
    Mode_of_Transportation ="Use Bike" 
elif Distance >= 15:
    Mode_of_Transportation = "Use Car"  
print("Mode_of_Transportation:",Mode_of_Transportation)           
     
