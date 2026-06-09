def mirrored_triangle(rows):
    for i in range(1, rows+1):
        spaces = " " * (rows - i)
        stars = "* " * i
        print(spaces + stars)


mirrored_triangle(5) #=int(input("Enter the number of rows: "))