# Part B: Bug Hunt

count = 1
total = 0

# BUG 1: Added the missing colon at the end of the while statement.
# BUG 2: Changed < 5 to <= 5 so the loop also adds the number 5.
while count <= 5:
    total = total + count
    count = count + 1

# BUG 3: Used an f-string because a string cannot be joined directly to an integer.
print(f"Sum of 1 to 5 is: {total}")
