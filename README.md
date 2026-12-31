# CipherLab

**An interactive lab for classic ciphers, from a Caesar wheel to a working Enigma machine, and the techniques that break them.**

### [Open the live site](https://cipherlab-kappa.vercel.app/)

![The Caesar cipher page, with a wheel you can turn](screenshots/caesar.png)

CipherLab shows how each cipher works while you use it. Turn the wheel, watch letters move across a Playfair square, or follow one letter through the Enigma rotors. Then switch sides and break the codes.

## Highlights

- **Enigma I simulator** with five rotors, reflector B, a plugboard and the machine's double-stepping rotor behaviour
- **Automatic Vigenère solver** that recovers the keyword from the coded text alone
- **Caesar codebreaker** that ranks all 26 shifts against English letter frequencies
- **Live brute-force search** through up to 78,074,896 four-character codes, without freezing the page
- **Responsive layout** that works on phones and respects reduced-motion settings
- **No frameworks and no build step**: plain HTML, CSS and JavaScript in one file

| Enigma | Playfair |
| --- | --- |
| ![The Enigma page, with rotors, plugboard and lamps](screenshots/enigma.png) | ![The Playfair page, with a pair highlighted on the key square](screenshots/playfair.png) |

## What you can explore

| Page | What it does |
| --- | --- |
| Caesar | Encode and decode on a draggable wheel, then crack the result |
| Rail fence | See the message as a zigzag and solve for the number of rails |
| Vigenère | Use a keyword cipher, then break it without the keyword |
| Pigpen | Turn text into symbols, or tap symbols to decode them |
| Playfair | Pick any pair of letters to see which rule moves it |
| Enigma | Set up the machine, type a message and trace the last letter |
| Code lock | Brute-force a code and see how length changes the time needed |
| Sealed notes | Crack coded notes in as few tries as possible |

## How the codebreaking works

![The Vigenère page, showing how each letter gets its own shift](screenshots/vigenere.png)

**Caesar.** Each of the 26 possible shifts is undone and scored by the log-likelihood of its letters in everyday English. The highest score wins.

**Vigenère.** For each possible keyword length up to 12, the text is split into columns and every column is solved as its own Caesar cipher. Longer keywords carry a penalty, so the solver does not pick a long key just because it fits by chance. It needs a reasonable amount of text and warns when there is too little.

**Rail fence.** Every rail count from 2 to 8 is tried and scored by how many common English letter pairs appear.

**Code lock.** Four nested counters check each combination in order. The work runs in slices of about 12 milliseconds per frame, which keeps the page responsive during the search.

## Accuracy and limits

- The Playfair, rail fence and Enigma ciphers were checked by hand in the browser against well-known published examples. For instance, with rotors I, II and III set to A and no plugboard, typing `AAAAA` on the Enigma gives `BDZGO`. There is no automated test suite yet.
- The Enigma's ring settings are fixed at A.
- The solvers assume English text and can be wrong on short messages.
- These are historical ciphers, included for learning. None of them is safe for real secrets.

## Run it locally

```bash
git clone https://github.com/Britisha26/CipherLab.git
```

Then open `cipher-lab.html` in a browser. There is nothing to install.

## Where it started

CipherLab is built from scratch. It began with three Python scripts I wrote by hand, which are still in the repo:

- `Caesar Cipher.py` shifts a sentence by a chosen amount
- `All Combinations of Numeric 4 Pin.py` prints all 10,000 four-digit codes
- `All Combinations of Ascii 4 Pin.py` prints all 78,074,896 four-character codes, which takes a long time

The Code lock page searches in the same order as those scripts.

## Built with

HTML, CSS, JavaScript, SVG and Python. Fonts are Bodoni Moda and Jost, from Google Fonts.
