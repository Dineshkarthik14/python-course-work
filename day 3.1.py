Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#str list tuple set dict
s='python programming'
'python' in s
True
'z' in s
False
'y' not in s
False
1=[1234]
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> l=[1234]
>>> 4 in l
False
>>> 5 noy in l
SyntaxError: invalid syntax
>>> 5 not in l
True
>>> t=(10,20,30,40)
>>> 40 in t
True
>>> 50 not in t
True
>>> s={1,2,3}
>>> 3 in s
True
>>> d = {1:10,2:20,3:30,4:40}
>>> 1 in d
True
>>> 10 in d
False
>>> 4 in d
True
>>> 40 in d
False
>>> c = 'code'
>>> 'o' inm c
SyntaxError: invalid syntax
>>> 'o
SyntaxError: unterminated string literal (detected at line 1)
>>> 'o' in c
True
>>> #identity operator
>>> l=[1,2,3,4,5]
>>> m=[1,2,3,4,5]
>>> l==m
True
>>> l is m
False
>>> id(1)
140734345213048
>>> id(m)
2269508414208
>>> n =l
>>> n
[1, 2, 3, 4, 5]
