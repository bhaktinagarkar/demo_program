print("bhakti")
name="bhakti"
print(name.upper())

#1. Print "Python" five times.
print("Python")
print("Python")
print("Python")
print("Python")
print("Python")

#2. Print your name three times.
print(name)
print(name)
print(name)

#3. Print * ten times.
print("*" * 10)

#4. Take a word from the user and repeat it five times.
word = input("Enter a word: ")
print(word * 5)

#5. Print "Hello " ten times.
print("Hello " * 10)
#1. Print the first character of "Python".
print("Python"[0])
#2. Print the last character of "Programming".
print("Programming"[-1])
#3. Print the third character of "Computer".
print("Computer"[2])
#4. Print the second-last character of "Engineering".
print("Engineering"[-2])
#5. Take a word from the user and print its first and last characters.
word = input("Enter a word: ")
print(word[0] + word[-1])

##################   11. lstrip() – Remove Left Spaces    ##################3
#1. Remove left-side spaces from "   Python".
print("       python".lstrip())

#2. Take a name with extra left spaces and clean it.
name = input ("Enter your name with extra left spaces :")
name =name .lstrip()
print(name)

#3. Remove left-side spaces from "   Hello World   ".
print("    hello world    " .lstrip())

#4. Take a sentence from the user and remove left-side spaces.
sentence = input ("Enter sentence with extra left spaces:")
sentence = sentence.lstrip()
print(sentence)