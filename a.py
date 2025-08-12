print("Hello Iam AI bot.What's your name :")

name = input()
print(f"Nice to meet you!😊{name}")
print("how are you feeling today❓❓❓")
mood = input().lower()
if  mood =="good" or mood=="amazing" or mood=="great":
    print("😊I am happy that you are feeling good today")

elif mood=="bad" or mood=="worse" or mood=="pathetic":
    print("😔I am sorry to hear that")

else:
    print("Its fine")

print("It was nice talking with you {name}.goodbye👋")