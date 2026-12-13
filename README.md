# Hangman

A terminal Hangman game in Python, made as my first-semester university project.

Requires Python 3.7 or newer. No extra packages are needed.

## How to run

```bash
git clone https://github.com/<your-username>/Hangman-Terminal.git
cd Hangman-Terminal
python hangman.py
```

On Windows you can also use `py hangman.py`.

## How to play

Enter a name, then guess one letter at a time. Each wrong guess adds one part to the drawing. You have six chances. A repeated guess, a number or more than one letter costs nothing. Enter `y` to play another round.

## How the code works

| Function | What it does |
| --- | --- |
| `main()` | Starts the game, chooses a word and keeps the score. |
| `load_words()` | Reads the word list, one line at a time. |
| `show_board()` | Prints the picture, hidden word, guesses and chances. |
| `get_guess()` | Keeps asking until it gets a new letter. |
| `play_round()` | Checks the letter and returns `"Won"` or `"Lost"`. |
| `save_result()` | Adds one line to the game history. |

### Arrays and loops

Python lists serve as arrays in this game. The list called `hidden` holds the letters you can see. The `guessed` list remembers your guesses. `STAGES` holds seven pictures. Index 0 is the empty drawing and index 6 is the completed drawing.

Suppose the word is APPLE. At first, `hidden` looks like this.

```
_ _ _ _ _
```

Guess P. A `for` loop checks each position in APPLE. Positions 1 and 2 both contain P because Python starts counting at 0. The board now shows

```
_ P P _ _
```

The `while` loop repeats while at least one blank remains and you still have a chance left.

### Structure

A dictionary groups related values into one player record.

```python
player = {"name": "Taha", "Won": 0, "Lost": 0}
```

Each key names a field. `play_round()` returns `"Won"` or `"Lost"`, so `player[result] += 1` adds one to the field with that name. The score on screen starts over each time you run the program.

### File handling

`words.txt` holds 40 words. You can add your own using one word per line with letters A to Z. Restart the game after editing. If the file is missing, the program creates a small starter list.

`results.txt` appears after your first completed round. Each line records the name, outcome and word, for example

```
Taha | Won | APPLE
```

Open the file in a text editor to see past games. Mode `"r"` reads a file, `"w"` writes the starter list and `"a"` adds a result at the end without erasing previous rounds. The `with` statement closes the file for you.

## Quick demo

To practise with a known word, make a copy of the game folder. In that copy, put only `APPLE` in `words.txt`. Guess P twice, then A, L and E. The second P should cost nothing. Check `results.txt` after winning.
