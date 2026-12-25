def DisplayGrade(Marks):
    if(Marks >= 75):
        print("Distinction")
    elif(Marks >= 60):
        print("First Class")
    elif(Marks >= 50):
        print("Second Class")
    else:
        print("Fail")


def main():
    Marks = float(input("Enter marks :"))

    if(Marks >= 0 and Marks <= 100):
        DisplayGrade(Marks)
    else:
        print("Enter marks between 0 and 100")


if __name__ == "__main__":
    main()
