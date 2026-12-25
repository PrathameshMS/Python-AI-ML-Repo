def AreaRectangle(Length, Width):
    Area = Length * Width
    return Area


def main():
    Length = float(input("Enter length :"))
    Width = float(input("Enter width :"))

    Ans = AreaRectangle(Length, Width)
    print("Area of rectangle :", Ans)


if __name__ == "__main__":
    main()
