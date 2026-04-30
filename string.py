Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# string methods
a
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a
NameError: name 'a' is not defined
# string methods
a="python"
len(a)
6
b="python course"
len(b)
13
c=""
len(v)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    len(v)
NameError: name 'v' is not defined
d=" "
len(d)
1
#len()

#count
a="teinkle twinkle little star"
'
count(a)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle")
1
a.count("t")
5
a.count("l")
4
a.count(" ")
3

# find a string
a="code"
a[2]
'd'
a.find("d")
2
a.find[2]
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a.find[2]
TypeError: 'builtin_function_or_method' object is not subscriptable
a.find["d"]
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a.find["d"]
TypeError: 'builtin_function_or_method' object is not subscriptable
a.find("c")
0
a="hello"
a.find("l")
2
# defaultly take fist num
a[2:4]
'll'

#escape sequences
#\n->new line
#\t->new tab
a="name\nmobile no\tmail id"
print(a)
name
mobile no	mail id
a="name:smily\nmobile no:9494035292\tmail id:smily@gmail.com"
print(a)
name:smily
mobile no:9494035292	mail id:smily@gmail.com


#replace
a="wait until you succeed"
a.replace("wait,work")
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    a.replace("wait,work")
TypeError: replace() takes at least 2 positional arguments (1 given)
a.replace("wait","work")
'work until you succeed'
a.replace("until","then")
'wait then you succeed'
b=a.replace("work","wait")
print(b)
wait until you succeed

#upper
a="smily"
a.upper()
'SMILY'
a.lower()
'smily'
a="python"
a.capitalize()
'Python'
a="python course"
a.capitalize()
'Python course'
a.title()
'Python Course'
a[0].upper
<built-in method upper of str object at 0x00007FFE69EA5BC8>
a[0].upper()
'P'


# conditions
a="smily"
a.is upper()
SyntaxError: invalid syntax
a.isupper()
False
a.islower()
True
a="SMILY"
a.isupper()
True
a.isalpha()
True
b="123456"
a.isalpha()
True
b.isalpha()
False
b.isdigit()
True
b.isnumeric()
True
c="python coading"
c.isalpha()
False
d="pyhon_class"
c.isalpha()
False
#digit&numeric
a=1231214
a.isdigit()
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    a.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
a="123242"'
SyntaxError: unterminated string literal (detected at line 1)
a="123445"
a.isdigit()
True
a.isnumeric()
True
a="4/6"
a.isdigit()
False
#alnum
a="smily12346"
a.isalpha()
False
a.isdigit()
False
a.isalnum()
True
a="12134@4253"
a.isalnum()
False
a="4/5"
a.isalnum"
SyntaxError: unterminated string literal (detected at line 1)
a.isalnum()
False

#decimal
a="7.8"
a.isdecimal()
False
b=8.0
a.isdecimal()
False
a="3"
a.isdecimal()
True


#concatination
a="smily dasari"
a="smily"
b="dasari"
print(a+b)
smilydasari
print(a+" "+b)
smily dasari
print(a.title()+" "+b.title())
Smily Dasari
smily(a+" "+b.title())
Traceback (most recent call last):
  File "<pyshell#116>", line 1, in <module>
    smily(a+" "+b.title())
NameError: name 'smily' is not defined
print(a+" "+b.title())
smily Dasari


#strip
a='       smily       '
a.strip()
'smily'
a.lstrip()
'smily       '
a.rstrip()
'       smily'


#split
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
a="i am apython full stack trainee
SyntaxError: unterminated string literal (detected at line 1)
a="i am apython full stack trainee"
a.split()
['i', 'am', 'apython', 'full', 'stack', 'trainee']
a="pythonfullstack"
a.split()
['pythonfullstack']
d.split("-")
['pyhon_class']


#join
a="apple","banana","mango"
""join(a)
SyntaxError: invalid syntax
"".join(a)
'applebananamango'
" ".join(a)
'apple banana mango'
"d".join(a)
'appledbananadmango'
b="apple"," ","banana"
"".join(b)
'apple banana'
" ".join(b)
'apple   banana'


#formatting
a=5
b=4
print(a+b)
9
#formatting
print("the sum is",a+b)
the sum is 9
city="hyderabad"
print("the city is",city)
the city is hyderabad


#format
a="smily"
b="venni"
print("hello {} {}",format(a,b))
Traceback (most recent call last):
  File "<pyshell#162>", line 1, in <module>
    print("hello {} {}",format(a,b))
ValueError: Invalid format specifier 'venni' for object of type 'str'
print("hello {} {}".format(a,b))
hello smily venni
print("hello {} hello {}".format(a,b))
hello smily hello venni
a="smily"
b="indu"
c="joshika"
print("hello {} {} {}".format(a,b,c))
hello smily indu joshika
print("hello {} hello {} hello {}".format(a,b,c))
hello smily hello indu hello joshika


#abstring
a="chota"
b="bheem"
print(f"hello {a} {b}")
hello chota bheem
print(f"hello {a} hello {b}")
hello chota hello bheem

a=4
b=8
print("multiplication is {} {}".format(a*b))
Traceback (most recent call last):
  File "<pyshell#180>", line 1, in <module>
    print("multiplication is {} {}".format(a*b))
IndexError: Replacement index 1 out of range for positional args tuple
print(a*b)
32
c=a*b

a=4
b=6
print(f"multiplication is {a}*{b})
      
SyntaxError: unterminated f-string literal (detected at line 1)
print(f"multiplication is {a}*{b}")
      
multiplication is 4*6
a=8
      
b=4
      
#multiplication
      
a=5
      
b=8
...       
>>> c=a*b
...       
>>> print("the product is {}".format(C))
...       
Traceback (most recent call last):
  File "<pyshell#194>", line 1, in <module>
    print("the product is {}".format(C))
NameError: name 'C' is not defined. Did you mean: 'c'?
>>> print("the product is {}".format(c))
...       
the product is 40
>>> print(f"the product is {c}")
...       
the product is 40
>>> # without variable
...       
>>> print("the product is {}".format(a*b))
...       
the product is 40
>>> print(f"the product is {a*b})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"the product is {a*b}")
...       
the product is 40
>>> the product is 40
...       
SyntaxError: invalid syntax
>>> # result with value
...       
>>> print(f"the product is {a} {b}={a*b}")
...       
the product is 5 8=40
>>> print(f"the product is {a}*{b}={a*b}")
...       
the product is 5*8=40
>>> print("the product is {}*{}={}".format(a*b))
...       
Traceback (most recent call last):
  File "<pyshell#205>", line 1, in <module>
    print("the product is {}*{}={}".format(a*b))
IndexError: Replacement index 1 out of range for positional args tuple
>>> print("the product is {}*{}={}".format(a,b,a*b))
...       
the product is 5*8=40
