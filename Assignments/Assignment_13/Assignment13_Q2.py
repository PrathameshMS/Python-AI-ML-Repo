def AreaCircle(Radius):
    Area = 3.14 * Radius * Radius
    return Area


def main():
    Radius = float(input("Enter radius :"))

    Ans = AreaCircle(Radius)
    print("Area of circle :", Ans)


if __name__ == "__main__":
    main()
