def Square(No):
    Result = None
    Result = No * No
    return Result


def main():
    No = int(input("Enter the number :"))

    Ans = Square(No)
    print("Square is :", Ans)


if __name__ == "__main__":
    main()
