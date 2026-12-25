def Binary(No):
    if(No == 0):
        return "0"

    Bin = ""

    while(No > 0):
        Rem = No % 2
        Bin = str(Rem) + Bin
        No = No // 2

    return Bin


def main():
    No = int(input("Enter the number :"))

    if(No >= 0):
        Ans = Binary(No)
        print("Binary equivalent :", Ans)
    else:
        print("Enter a non-negative number")


if __name__ == "__main__":
    main()
