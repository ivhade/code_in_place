import random

# setting number limits
MIN_NUM = 10
MAX_NUM = 99

guess_start = True


def main():
    print("Khansole Academy")
    guess_start = True
    check_guesses = 0
    # TODO: your code here

    # start guess
    while guess_start:
        # get two numbers randomly
        number1 = random.randint(MIN_NUM, MAX_NUM)
        number2 = random.randint(MIN_NUM, MAX_NUM)

        # add the numbers
        result = number1 + number2

        # ask user to guess the answer
        print("What is", number1, "+", number2, "?")

        # ask user to type in their input
        guess = int(input("Your answer:", ))

        # check if user's guess matches with the actual answer
        if guess == result:

            # check the number of correct guesses
            check_guesses += 1
            print("Your answer:", result)
            print("Correct!")
            print("You've gotten", check_guesses, "correct in a row.")

            # if user gets 3 guesses, it prints this
            if check_guesses == 3:
                print("Congratulations! you mastered addition")

                # end guess
                guess_start = False


        else:
            print("Incorrect.")
            print("The expected answer is ", result)


if __name__ == '__main__':
    main()