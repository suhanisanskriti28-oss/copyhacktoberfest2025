import random  

secret_num = random.randint(1, 100)

print("Welcome to 'Guess the Number Game'!")
print("I'm thinking of a number between 1 and 100.")

guess = None  
attempt = 0  

while guess != secret_num:
    guess = int(input("Take a guess: "))  
    attempt += 1  

    if guess < secret_num:
        print("Number is too small! Try again.")
    elif guess > secret_num:
        print("Number is too big! Try again.")
    else:
        print(f"Congratulations! You guessed it in {attempt} attempts!")