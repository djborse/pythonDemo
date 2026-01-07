
##################### Variable Length positional argument ( 0...n)
#*args : Handling variable Length positional argument ( 0...n)
# *args are of type tuple
def student_details(id, name,*marks):
    if(len(marks)==0):
        print(f"Student {name} with  {id} has no marks")
    else:
        percent = sum(marks)/len(marks);
        print(f"Student {name} with {id}  secured {percent}%")

student_details(11,"Amol",75,70,85,90)
student_details(21,"Pratik",95,65,78)
student_details(31,"Suresh",68,74,98,74)
student_details(41,"Ramesh",85,89,91)
student_details(41,"Ron",)
#====END ==========================================================

###################### Function with arguments ####################
#Default Argument
def Add(a, b, c=70):
    print(f"a = {a}, b = {b} c={c}")
    return a+b+c

#*args : Variable Length positional argument

def Add2(*args):
    return sum(args)
Sum = Add(10,20,30)
print(f"Sum= {Sum}")
Sum =Add(10,50)
print(f"Sum= {Sum}")
#Keyword Argument
Sum =Add(c=40, b=45, a=20)
print(f"Sum= {Sum}")

#Variable argument to function
Sum = Add2(40, 10,8,9)
print(f"Sum= {Sum}")
#====END ==========================================================

##### Variable length keyword argument
### kwargs is of type dict
def func(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} = {value}")

func(a=1, b=2, c=3)
func(b=89, c=78, a=50, d=23,)

## variable positional argument with variable keyword argument
def student_details2(id, name,*extra, **marks):
    print("====> variable positional argument with variable keyword argument");
    if(len(marks)==0):
        print(f"Student {name} with  {id} has no marks")
    else:
        percent = sum(marks.values())/len(marks);
        print(f"Student {name} with {id}  secured {percent}%")

    print(f"{name}  does extra '{extra}'")

student_details2(21,"Amol",physics=75,math=70,eng=85,marathi=90)
student_details2(41,"Amol","football",physics=75,math=70,eng=85,marathi=90)
student_details2(41,"Amol","football","debates",physics=75,math=70,eng=85,marathi=90)

#====END ==========================================================

############ Docstring in Python function
# Function comment or help to be define in start of function which will be
# return with call help(func_name)
# It should be first thing in function starts and end with with 3 double quotes
# used for documentation of function
def divide(Number1, Number2):
    """
    Number1: Number to be divided  ( Nymerator)
    Number2: A number thats divides Number1 ( Denomenator)
    :return: float ( if Number2 is non-Zero) OR str( Number2 is Zero)
    """
    if(Number2==0):
        return "Cannot divide Number with Zero."
    return Number1/Number2

help(divide)
#====END ==========================================================

############# Recursive function ######################
# Function call itself until specific condition is not met
# global variable , Local variable . To use global variable inside function use global <variable>
