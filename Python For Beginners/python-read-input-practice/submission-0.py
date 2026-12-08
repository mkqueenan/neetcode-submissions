def add_two_numbers() -> int:
    user_in = input().split(",")
    return sum(int(x) for x in user_in)



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
