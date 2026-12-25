def SumDigits(No):
    Sum = 0
    No = abs(No)

    while(No > 0):
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum


def main():
    No = int(input("Enter the number :"))
    Ans = SumDigits(No)
    print("Sum of digits :", Ans)


if __name__ == "__main__":
    main()
