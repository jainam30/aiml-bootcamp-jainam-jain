list1 = [1, 2, 3]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("The list is a palindrome")
else:
    print("The list is not a palindrome")