#Type Conversions
print("Type Conversions")

print("1.Implicit Type Conversion")

n1=10
n2=5.25
n=n1+n2
print(n)
print(type(n1),type(n2),type(n))

print("---------------------------")

print("2.Explicit Type Conversion")
a,b=10,4
c=a/b
print(c)
print(int(c))
print(int(2.999999999999999))

print("---------------------------")

#Int to other Datatypes
num=10
print(num,type(num))
float_val=float(num)
print(float_val,type(float_val))
str_val=str(num)
print(str_val,type(str_val))
bool_val=bool(num)
print(bool_val,type(bool_val))

#Float to other Datatypes
num=4.56
print(num,type(num))
int_val=int(num)
print(int_val,type(int_val))
str_val=str(num)
print(str_val,type(str_val))
bool_val=bool(num)
print(bool_val,type(bool_val))

#String(num) to other Datatypes
s=("12345678")
print(s,type(s))
print(int(s))
print(float(s))
print(bool(s))
print(list(s))
print(tuple(s))
print(set(s))

#String to other Datatypes
s="codegnan"
print(bool(s))
print(list(s))
print(tuple(s))
print(set(s))

#List to other Datatypes
l=[1,2,3,4,5,6,6,5]
print(bool(l))
print(tuple(l))
print(set(l))

#Tuple to other Datatypes
t=(1,2,3,4,5,6,6,7)
print(bool(t))
print(list(t))
print(set(t))

#Set to other Datatypes
s={1,2,3,4,5}
print(bool(s))
print(list(s))
print(tuple(s))



















