def CountDigits(No):
    Count = 0

    if(No == 0):
        Count = 1
    else:
        No = abs(No)
        while(No > 0):
            Count = Count + 1
            No = No // 10

    return Count


def main():
    No = int(input("Enter the number :"))
    Ans = CountDigits(No)
    print("Count of digits :", Ans)


if __name__ == "__main__":
    main()
