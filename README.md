# lorem
lorem fills a text box with believable Latin-flavoured filler, by the paragraph, the sentence or the single word, without ever fetching anything from the internet.


---

## In one paragraph

Designers need a block of text to see how a layout breathes. Developers need a thousand-character string to test a truncation rule. Writers need something that is clearly not real copy so that nobody mistakes it for the finished version. lorem produces all of that from a word list baked into the program itself. It works on a plane, behind a firewall, and on a machine you do not want phoning home.

---

## Table of contents

1. Running it
2. The controls
3. How the text is made
4. Keyboard
5. Saved settings
6. What it cannot do
7. Questions
8. Plans
9. License

---

## 1. Running it

Python 3.8+ with tkinter is the only requirement.

    python3 app.py

The released bundle runs the same way:

    python3 lorem.pyz

## 2. The controls

Across the top there is a number box (1 to 1000), a drop-down with three choices (paragraphs, sentences, words), and two check boxes.

- **Start with classic line.** When ticked, the output begins with the familiar opening phrase "Lorem ipsum dolor sit amet, consectetur adipiscing elit". For words mode it supplies the first seven words of it; for sentences, the first sentence; for paragraphs, the first paragraph opens with it.
- **Wrap in <p>.** Only affects paragraph mode. Each paragraph is placed inside paragraph tags on its own line, so you can paste it straight into an HTML file.

Below that are three buttons: Generate, Copy and Save as .txt. The text area is editable, so you can trim the result by hand before copying. A status line under the text area reports the word and character count of what you see.

Every press of Generate produces fresh random text. There is no seed control in the window, so two runs will not match.

## 3. How the text is made

The word list has roughly a hundred and thirty entries, a mix of the traditional filler vocabulary and a handful of extra words so that long outputs do not repeat as visibly. Words are picked uniformly at random.

A sentence is between 6 and 14 words, capitalised, ended with a full stop, and given one comma in the middle if it is longer than eight words. A paragraph has three to six sentences. Nothing is grammatical, and it is not meant to be.

Asking for 1000 paragraphs works, and takes a moment, but the text box will happily scroll through it. Counts above 1000 or below 1 are rejected with a message rather than silently clamped.

## 4. Keyboard

| Shortcut | Action |
| --- | --- |
| Ctrl+G (Cmd+G) | Generate |
| Ctrl+Enter | Generate |
| Ctrl+Shift+C (Cmd+Shift+C) | Copy everything in the text box |
| Ctrl+S (Cmd+S) | Save as a text file |

Plain Ctrl+C is left alone, so it copies only what you have selected, as usual.

## 5. Saved settings

The last unit, count and both check box states are written when you close the window to `~/.config/lorem/settings.json` (`%APPDATA%\lorem\settings.json` on Windows). The generated text is not stored.

## 6. Limits

- Latin-style filler only. No other languages, no names, addresses or dates.
- No lists, headings or markdown output.
- No reproducible seeds from the interface.
- Saving offers a .txt or .html extension but writes exactly what is in the box. It does not wrap your text in a full HTML document.
- Very large requests fill memory proportionally; stick to a few hundred paragraphs at most.

## 7. Questions

**Is this the original Cicero text?**
No. It is a loose imitation drawn from a small word list, so please do not quote it as Latin.

**Why do I sometimes see the same word twice in a row?**
Picks are independent, so repeats happen. Generate again if it bothers you.

**Can I add my own words?**
Not from the window. The list is the WORDS string near the top of app.py, and you can edit it freely.

**Where did my count go?**
If you type something that is not a number, the status line complains and nothing is replaced. Fix the box and try again.

## 8. Plans

A seed field, a "startup pitch" vocabulary for more modern-sounding filler, and list and heading output are on the wish list.

## Recipes

**A quick hero-section test.** Set the unit to sentences and the count to 2, untick the classic line, and press Generate. Two lines are enough to see how a headline and sub-headline wrap.

**A card grid.** Ask for 12 sentences and cut them apart with the keyboard. Each one is a plausible card blurb of different length, which is what you want when checking that cards in a row stay even.

**Truncation testing.** Switch to words, enter 200, and generate. The count line shows the length in characters, so you know how far past a 140 or 280 limit you are.

**Pasting into a CMS.** Choose paragraphs, tick the paragraph-tag option, generate, then copy. The result is one tagged paragraph per line, and rich-text editors that accept HTML paste will keep the breaks.

## Behind the scenes

Generation is a handful of small functions at the top of app.py: one picks words, one makes a sentence, one makes a paragraph, and one dispatches on the unit. They take an optional random seed, which is why the logic is simple to test from a Python prompt even though the window never exposes it. The window itself only reads the three inputs, calls the generator, and swaps the text box contents.

When the classic opening is requested for paragraph mode, the first sentence of the first paragraph is swapped for the opening phrase and the remaining sentences are kept, so paragraph one is not shorter than the rest.

The status line is recalculated each time you generate. It does not update as you hand-edit the text box, so if you delete half the output the numbers will be stale until the next press of Generate.

## Compatibility notes

The app uses the themed widgets that ship with tkinter, so it follows the platform look on Windows and macOS and the plain default theme on Linux. Layout is a single column that resizes; the text box takes all spare room. On very old Tk builds the drop-down and spin box look slightly different but behave the same.

## 9. License

MIT, see LICENSE.
