# a = 42
# b = 3.14
# c = "hello AI"
# d = [1,2,3]
# e = {"X": 10}
# f = True
# g = None

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))
# print(type(f))
# print(type(g))

# score_text = "85"
# score_number = int(score_text)
# print(score_number + 10)

# a = 10
# b = 3

# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)
# print(a // b)
# print(a ** b)

# x = 18 
# y = 20

# print(x == y)
# print(x < y and x > 10)
# print(not (x == y))

# grade = 78

# if grade >= 90:
#     print("Exellent")
# elif grade >= 75:
#     print("paased")
# else:
#     print("needs Improvement")  

# weather = "sunny"
# has_umbrella = False

# if weather == "sunny":
#     if has_umbrella:
#         print("you're covered")
#     else:
#         print("you might get wet")
# else:
#     print("Enjoy the sumshine")           

# fruits = ["apple","banana","mango"]

# for fruit in fruits:
#     print("i like", fruit)

# for i in range(1,7):
#     print("Count:", i)

# attempts = 0 

# while attempts < 3 :
#     print("Attempt number", attempts + 1)
#     attempts +=1

# scores = [88,92,79,95]

# print(scores[0])
# print(scores[-1])
# scores.append(100)
# print(len(scores))
# print(len(scores) / len(scores))

# for score in scores:
#     if score >=  90:
#         print(score, "is a high score")

# print(scores)

# student = {
#     "name" : "kevin",
#     "age" : 22,
#     "grades" : [89,92,75]
# }

# print(student["name"])
# print(student["grades"][1])
# student["age"] = 23
# student["year_level"] = 3

# for key, value in student.items():
#     print(key, ":", value)

# def calculate_average(number):
#     total = sum(number)
#     count = len(number)
#     return total / count

# result = calculate_average([80,90,100])
# print(result)

# def classify_bmi(bmi):
#     if bmi < 18.5:
#         return "underweight"
#     elif bmi < 25:
#         return "Normal" 
#     elif bmi < 30:
#         return "Overweight" 
#     else:
#         return "Obese"

# print(classify_bmi(24))        

# def greet(name+"Student"):
#     print("Hello", name)

# greet()
# greet("RM")   

# def heath_check (temperature, has_cough):
#     if temperature > 38 and has_cough:
#         return "possible flu, see a doctor"
#     elif temperature > 38:
#         return "fever detected, monitor closely"
#     elif has_cough:
#         return "Mild cough, rest and hydrate"
#     else:
#         return " no symtoms detected"
# print(heath_check(39, True))             

# def assistant(user_input):
#     user_input = user_input.lower()

#     if "hello" in user_input:
#         return "hi there! how can i help you?"

#     elif "weather" in user_input:
#         return "its sunny today"

#     elif "time" in user_input:
#         return "time to code"

#     elif "bye" in user_input:
#         return "Goodbye"
#     else:
#         return " soory, i dont understand that"

# while True:
#     text = input("YOU: ")
#     if text.lower() == "quit":
#         break
#     print("Assisirtant:", assistant(text))                        

def check_adoption_ready(species,age_month,vaccinated):
    if species not in ["dog","cat",]:
        return "unsupported species"
    elif not vaccinated:
        return "Not ready: needs vaccination"
    elif age_months < 2:
        return " Not ready: tyoo young"
    else:
        return "ready for adoption" 

dog_list = []
cat_list = []
waiting_for_vaccination = 0

while True:
    species_input = input("Enter animal species (dog/cat, or 'done' to stop): ").strip().lower()

    if species_input == "done":
        break

    name = input("Enter animal's name: ").strip()
    age_input = int(input("Enter age in months: "))
    vaccinated_input = input("is the animal vaccinated? (yes/no): ").strip().lower() 

    is_vaccinated = vaccinated_input == "yes"

    result = check_adoption_ready(species_input, age_input, is_vaccinated)

    if result == "Ready for adoption":
        if species_input ==  "dog":
            dog_list.append(name)
        elif species_input == "cat":
            cat_list.append(name)
        print(name + ": Ready for adoption!")
    elif result == "Not ready: needs vaccination:":
        waitong_for_vaccination +=1
        print(name + ": ot ready, needs vacciantion.") 
    elif result == "Not ready: too young":
        print(name + "Not ready, too young for adoption")
    else:
        print(name + ": Undupported species, not added to any list") 

    print()

print("Dog List:", dog_list)  
print("Cat List:", cog_list)                
print("Animals waiting on vaccition", waiting_for_vaccination)
