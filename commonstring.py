str1 = "Hello World"
str2 = "Python Programming"
def find_common_letters(s1, s2):
    return set(s1) & set(s2)
common = find_common_letters(str1, str2)
print(f"The common letters between '{str1}' and '{str2}' are: {common}")