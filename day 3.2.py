Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #int float str list tuple set dict bool
>>> name = input()
xyz
>>> name
'xyz'
>>> name = input("Enter the name:")
Enter the name:xyz
>>> name
'xyz'
>>> name = input("Enter the name:")
Enter the name:12345678
>>> name
'12345678'
>>> Mark = input("Enter the name")
Enter the name
>>> Mark = input("Enter the mark: ")
Enter the mark: 50
>>> mark
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    mark
NameError: name 'mark' is not defined. Did you mean: 'Mark'?
>>> mark = input("Enter the mark: ")
Enter the mark: 50
>>> mark
'50'
>>> mark = int(input("Enter the mark: "))
Enter the mark: 80
>>> mark
80
>>> type(mark)
<class 'int'>
>>> price = float(input("Enter the price: "))
Enter the price: 45.56
>>> price
45.56
>>> #List
>>> names = input()
a b c d
>>> names
'a b c d'
>>> names = input().split(' ')
a bc dcd frger
>>> names
['a', 'bc', 'dcd', 'frger']
names
['a', 'bc', 'dcd', 'frger']
names = input().split()
fdghj fghj fghj gh jk
names
['fdghj', 'fghj', 'fghj', 'gh', 'jk']
marks = input().split()
1 2 3 4 5 6
marks
['1', '2', '3', '4', '5', '6']
map(int,input().split())
5 6 7 8 9 11
<map object at 0x000001FF46DEBF80>
marks = list(map(int,input().split(' ')))
1 v32 35 6 4 23452
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    marks = list(map(int,input().split(' ')))
ValueError: invalid literal for int() with base 10: 'v32'
marks = list(map(int,input().split(' ')))
1 32 35 6 4 23452
marks
[1, 32, 35, 6, 4, 23452]

#tuple
names = tuple(input().split())
sdf sdfgfs
names
('sdf', 'sdfgfs')
marks = tuple(map(int,input().split()))
1 3 5 6
marks
(1, 3, 5, 6)
prices = tuple(map(float,input().split()))
1 3 v4 v5
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    prices = tuple(map(float,input().split()))
ValueError: could not convert string to float: 'v4'
prices = tuple(map(float,input().split()))
1 3 4 5
prices
(1.0, 3.0, 4.0, 5.0)
