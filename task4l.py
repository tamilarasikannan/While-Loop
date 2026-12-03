secret_no=1880
attempts=1
while attempts>=1:
    guess_no=int(input("Guess the Number : "))
    if guess_no > secret_no:
        print("The Number is Too High ")
    elif guess_no < secret_no:
        print("The Numer is Too Low ")
        attempts+=1
    else: guess_no==secret_no
    print("Correct Guess")
    break