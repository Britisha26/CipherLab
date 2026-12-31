def myCaesarCipher(x, rot):
    n = ord(x)+rot
    if x.isupper():
        if n > 90:
            return chr(int((ord('A')-1) +(n%90)))
        return chr(int(n))
    if x.islower():
        if n > 122:
           return chr(int((ord('a')-1) +(n%122)))
        return chr(int(n))
    else:
        return x

x = cipher = ''
r = int(input("Rot No: "))
rot = r%26
sentence = input("Sentence: ")

for i in sentence:
    cipher += myCaesarCipher(i, rot)

print (cipher)

