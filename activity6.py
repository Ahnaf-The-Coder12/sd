def find_first_set_bit(n):
    if n == 0:
        return 0
    return (n & -n).bit_length()

num = int(input("Enter number: "))
print("Position of the first set bit:", find_first_set_bit(num))