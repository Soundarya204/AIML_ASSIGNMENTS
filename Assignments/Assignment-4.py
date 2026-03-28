#Assignment for (17/02/2026)
#Assignment Name: Logic Builder

#Question:Print numbers 1–50 with Fizz/Buzz logic and count occurrences.


#Description:Uses loops and conditions.

def fizzbuzz():
    fizz = buzz = fizzbuzz = 0

    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
            fizzbuzz += 1
        elif i % 3 == 0:
            print("Fizz")
            fizz += 1
        elif i % 5 == 0:
            print("Buzz")
            buzz += 1
        else:
            print(i)

    print("Fizz:", fizz)
    print("Buzz:", buzz)
    print("FizzBuzz:", fizzbuzz)

fizzbuzz()
