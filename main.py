#Greetings
print("WELCOME, I'm Elizabeth your virtual assistant!")
print(" ")
name = input("What is your name?:  ")
print(" ")

print(f"Hi {name}! Please note that I'm not a medical doctor, but i can guide you")
print(" ")

age = int(input("How old are you?:  "))
print(" ")

#symptoms
symptom1= input("Do you have a headache? (yes/no):  ")
symptom2= input("Do you have a body pain? (yes/no):  ")
symptom3= input("Do you have a fever? (yes/no):  ")

 # diagnosis based on users response
if symptom1 == "no" and symptom2 == "no" and symptom3 == "no":
    print("you do not have malaria yay👏")
    print(" ")
elif symptom1 == "yes" and symptom2 == "no" and symptom3 == "no":
    print("you may have the flu drink enough water 💧 and rest")
elif symptom1 == "yes" and  symptom2 == "yes" and symptom3 == "yes":
    print("so sorry 😢 about that, you may  have malaria, visit the doctor as soon as possible \n wish you speedy recovery")
    print(" ")
else:
    print(" Your symptoms are not clear, please visit the doctor ")

