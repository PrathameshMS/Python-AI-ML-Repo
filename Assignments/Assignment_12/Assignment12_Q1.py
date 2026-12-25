def ChkVowel(Char):
    if(Char in "aeiouAEIOU"):
        print("Vowel")
    else:
        print("Consonant")


def main():
    Char = input("Enter a character :")

    if(len(Char) == 1 and Char.isalpha()):
        ChkVowel(Char)
    else:
        print("Please enter a single alphabet")


if __name__ == "__main__":
    main()
