#Activity 1:
for i in range(10,0,-1):
    if i == 5:
        continue

    print(i)

#Activity 2:
word = input("Enter a word: ")
for i in word:
    if i == "a" or i == "A":
        print("A has been found")
        break
    else:
        print("A has not found")

#Activity 3:
num = int(input("Enter number: "))
for i in range(num):
    if i%20 == 0:
        print("Twist")
    elif i%15 == 0:
        pass
    elif i%5 == 0:
        print("Fizz")
    elif i%3 == 0:
        print("Buzz")
    else:
        print("Why?")