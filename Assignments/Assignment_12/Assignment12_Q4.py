def DisplayNumbers(No):
    for i in range(1, No + 1):
        print(i, end=" ")


def main():
    No = int(input("Enter the number :"))

    DisplayNumbers(No)


if __name__ == "__main__":
    main()
