# CipherLab

An interactive playground for classic ciphers and how to break them. It is one HTML file with no build step: open `cipher-lab.html` in a browser.

**Try it online: [britisha26.github.io/CipherLab](https://britisha26.github.io/CipherLab/)**

## Pages

- **Caesar**: a cipher wheel you can turn, plus a codebreaker that ranks all 26 shifts by letter frequency
- **Rail fence**: the message drawn as a zigzag, with a solver for the number of rails
- **Vigenère**: a keyword cipher, and a solver that recovers the keyword from the coded text
- **Pigpen**: messages as symbols, with a symbol keyboard for decoding
- **Playfair**: the five by five square, showing how each pair of letters moves
- **Enigma**: a working Enigma I with five rotors, reflector B and a plugboard (ring settings fixed at A)
- **Code lock**: a brute-force search for a four-character code, and how length changes the time needed
- **Sealed notes**: a small game of coded notes to crack

## Python scripts

The scripts the project grew from:

- `Caesar Cipher.py`: shifts a sentence by a chosen amount
- `All Combinations of Numeric 4 Pin.py`: prints all 10,000 four-digit codes
- `All Combinations of Ascii 4 Pin.py`: prints all 78,074,896 four-character codes, which takes a long time

These ciphers are for learning. None of them is safe for real secrets.
