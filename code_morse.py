import pandas as pd

"""read csv file to get morse code from csv & also catching errors """
try:
    df = pd.read_csv('morse.csv')

except FileNotFoundError:
    print("File Not found")

except IOError:
    print("Error Reading File")

else:
    print('file found!')

finally:
    print('complete')


    def find_spot():
        if beepers_present():
            pick_beeper()

            while beepers_present():
                move()
            put_beeper()

        else:
            turn_around()


    def turn_around():
        for i in range(2):
            turn_left()


    def main():
        move()
        while beepers_present():
            find_spot()
            turn_around()
            while front_is_clear():
                move()
            turn_around()
            move()


    # There is no need to edit code beyond this point
    if __name__ == '__main__':
        main()

        from karel.stanfordkarel import *

        """
        Each row starts with a stack of beepers. Karel should pick them
        up, one at a time, and spread them down the row. 
        Caution! Karel can't count, and starts with infinite beepers in
        her bag. How can you solve this puzzle?
        """


        def find_spot():
            if beepers_present():
                pick_beeper()

                while beepers_present():
                    move()
                put_beeper()

            else:
                turn_around()


        def turn_around():
            for i in range(2):
                turn_left()


        def main():
            while front_is_clear():
                move()
                find_spot()
                turn_around()
                while front_is_clear():
                    move()
                turn_around()

                # There is no need to edit code beyond this point


        if __name__ == '__main__':
            main()


