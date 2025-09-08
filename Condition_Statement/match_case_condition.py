# if we want to print day=1 --->> Monday

day=4

match day:
    case 1:
        print("Today is Monday")
    case 2:
        print("Today is Tuesday")
    case 3:
        print("Today is wednesday")

    case _:
        print("Not valid input")

# Example2 "or" example

num=3

match num:
    case 1:
        print("One")
    case 2 | 3:
        print("two or three")