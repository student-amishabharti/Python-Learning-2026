pet_species = input("Enter pet species",)
pet_age = int(input("Enter pet age"))
# pet_species = "cat"
# pet_age = 8

if pet_species == "dog" and pet_age < 2 :
    pet_food = "Puppy_food"
elif pet_species == "cat" and pet_age > 5:
    pet_food = "Senior cat food" 
else: 
    pet_food = "Unknown_food"    
print("pet_food is:",pet_food)    

