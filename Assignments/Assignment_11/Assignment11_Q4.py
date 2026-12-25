def Reverse(No):
    Rev = 0
    Sign = -1 if No < 0 else 1
    No = abs(No)

    while(No > 0):
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    return Rev * Sign


def main():
    No = int(input("Enter the number :"))
    Ans = Reverse(No)
    print("Reverse is :", Ans)


if __name__ == "__main__":
    main()
