Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#formatting
a =10
b =20
print(a+b)
30
print("the sum is",a+b)
the sum is 30
a ="vij"
print("the city is",a)
the city is vij
b ="python"
print("the cousre is",b)
the cousre is python
#concatenation
a="pyhton"
b ="course"
print(a+b)
pyhtoncourse
>>> print(a+" "+b)
pyhton course
>>> fname ="prasanna"
>>> lname ="konne"
>>> print(fname+" "+lname)
prasanna konne
>>> print(fname.tittle()+ " "+lname.tittle())
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    print(fname.tittle()+ " "+lname.tittle())
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
>>> print(fname.title()+" "+lname.title())
Prasanna Konne
>>> print((fname+lname).title())
Prasannakonne
>>> #format method()
>>> a ="Elsa"
>>> b="Anna"
>>> print("hi {}{}".format(a,b))
hi ElsaAnna
>>> print("hi {} {}".format(a,b))
hi Elsa Anna
>>> print("hi {} hi {}".format(a,b))
hi Elsa hi Anna
>>> #fstring
>>> a="mickey"
>>> b="mouse"
>>> print(f"hello {a}{b}")
hello mickeymouse
>>> print(f"hello {a} {b}")
hello mickey mouse
>>> print(f"hello {a} hello {b}")
hello mickey hello mouse
>>> a=2
>>> b=3
>>> print((a*b).format)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    print((a*b).format)
AttributeError: 'int' object has no attribute 'format'
