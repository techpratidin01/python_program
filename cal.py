''''def name_my():
	name="jpd"
	print(name)

print(name_my())
'''
'''def num_sum(a,b):
	sum=a+b
	return sum
b=num_sum(3,4)
print(b)'''
#Create a function with variable length of arguments
def name_school():
	name= "jain public school"
	return name
print(name_school())#return apan function me kar raha ha is liye hum print function ko kara te ha .

def roll_no():
  num=("roll no",93)
  print(num)
roll_no()#fun ko call karenge kyo ki vo print function me ho raha ha.

def fun_1(name):#it is an parameter 
	message = name + "jain"
	return message
print(fun_1("nitya"))#it is an argument...	


def fun_2(age , height):
	detail= (age , height)
	return(detail)	
print(fun_2(19,5.4))


def hello(number):
	add=number+69
	return add
print(hello(10))	
  

def weight_of_object (mass, gravity):
    weight = str(mass * gravity)+ ' N' # the value has to be changed to a string first
    return weight
print('Weight of an object in Newtons: ', weight_of_object(100, 9.81))  

#If we do not return a value with a function, then our function is returning None by default. To return a value with a function we use the keyword return followed by the variable we are returning. We can return any kind of data types from a function.

''''def is_even (n):
    if n % 2 == 0:
        return True    
    return False
print(is_even(10))
print(is_even(7))


def find_even_numbers(n):
    evens = []
    for i in range(n + 1):
        if i % 2 == 0:
            evens.append(i)
    return evens
print(find_even_numbers(10))

def generate_groups (team,*args):
    print(team)
    for i in args:
        print(i) 
generate_groups('Team-1','Asabeneh','Brook','David','Eyob')'''


#q2
def area(pei,r):
	circlearea = pei*r*r 
	return circlearea
print(area(3.14,2))	


def team_1(*arg):
	x = []
	for i in arg:
		x.append(i)

		
	return(x)	
li = ['australia','endland ','srilanka']	
print(team_1(*li))


# def qua_dratic(a,x,b,c):
# 	quadraticeq= a * pow(x,2)+b*x+c 
# 	return(quadraticeq)
# print(qua_dratic(2,2,3,4))	
def generate_groups (*args):
   
    for i in args:
        print(i) 
generate_groups('Team-1','Asabeneh','Brook','David','Eyob')

def season('autum','spring','summer','winter'):
	month=[]
	if("jan","feb","december"):
		print("winter")
	elif("")	










