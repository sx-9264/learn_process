name = "Tom"
print(f"|{name:>10}|")   # 右对齐，宽度10：|       Tom|
print(f"|{name:<10}|")   # 左对齐，宽度10：|Tom       |
print(f"|{name:^10}|")   # 居中，宽度10：|   Tom    |
print(f"|{name:*^10}|")  # 用*填充并居中：|***Tom****|

def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("level"))  # True
print(is_palindrome("hello"))  # False