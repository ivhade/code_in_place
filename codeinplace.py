from graphics import Canvas
import random

CANVAS_HEIGHT = 400
CANVAS_WIDTH = 400
# Name of the file to read in!
FILE_NAME = 'cswords.txt'


def get_words_from_file():
    """
    This function has been implemented for you. It opens a file,
    and stores all of the lines into a list of strings.
    It returns a list of all lines in the file.
    """
    f = open(FILE_NAME)
    lines = []
    for line in f:
        # removes whitespace characters (\n) from the start and end of the line
        line = line.strip()
        # if the line was only whitespace characters, skip it
        if line != "":
            lines.append(line)
    return lines


def main():
    # your code here :)
    # canvas width and height
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    # coloring canvas
    canvas.create_rectangle(0, 0, 400, 400, 'red')

    # creating a square for words
    rectangle_width = 300
    rectangle_height = 200
    x1 = (400 - rectangle_width) // 2
    y1 = (400 - rectangle_height) // 2
    x2 = x1 + rectangle_width
    y2 = y1 + rectangle_height

    # Get words from file i.e., calling the above function
    words = get_words_from_file()

    # start game
    while words:

        # getting random words
        word = random.choice(words)
        canvas.create_rectangle(x1, y1, x2, y2, 'blue', 'white')
        canvas.create_text((x1 + x2) // 2.5, (y1 + y2) // 2, text=word, font="Arial", color='white')

        # Ensure the next word comes up when the user presses enters
        guess = input(word)
        if guess:
            word = random.choice(words)
            canvas.create_rectangle(x1, y1, x2, y2, 'blue', 'white')
            canvas.create_text((x1 + x2) // 2.5, (y1 + y2) // 2, text=word, font="Arial", color='white')


if __name__ == '__main__':
    main()