from fontTools.varLib.mutator import percents

print("Welcome to my computer quiz!")

playing = input("Do you want to play?(Yes/No) ")

if playing.lower() !="yes":
    quit()
print("Okey let's play:)")
score=0
total_questions=5

a=input("What does the LCM stands for? ")
if a.lower()=="least common multiple" or "least common multiply":
    print("Correct!")
    score +=1
else:
    print("Wrong!")

b=input("What does the GCD stands for? ")
if b.lower()=="greatest common divisor":
    print("Awesome!")
    score +=1
else:
    print("Ohh No! :(")

c=input("what is the full form of Math? ")
if c.lower()=="mathematics":
    print("👍 Good job!")
    score +=1
else:
    print("⚠️ Oops! That's not right")

d=input("give answer for 2+8: ")
if d=="10":
    print("✔️ You got it!")
    score +=1
else:
    print("❌ Sorry, that’s incorrect")

e=input("Solve: 2x + 3 = 11, what is x? ")
if e=="4":
    print("✅ Well done! That's correct.")
    score += 1
else:
    print("🙁 Sorry, wrong answer.")

percentage=(score/total_questions)*100
print("You got", score, "out of", total_questions, "questions correct!")
print("Your percentage is", percentage, "%")
if percentage == 100:
    print("Excellent! Perfect score! ⭐")
elif percentage >= 80:
    print("Very Good! 🎉")
elif percentage >= 50:
    print("Good, but you can improve!")
else:
    print("Keep practicing!")