#learn py 

int = [3 , 5]
str = "t"

if "t" in str:
    print("true") 

#declaring an global variable  

# wht is global variable -> we create a variable outide of the function is called as global variable , 
#we can use global variable both inside and outside 
#variable can be created outsite the function are called as global variable

x = "awesome"

def myfunc():
  print("Python is " + x)

myfunc() 
#-------------------------------------------------------------------------------------------------


x = "ragunath suresh"
def myfunc():
   print("mr name is " + x)

myfunc()

#-----------------------------------------------------------------------------------------------------
#creating an both  inside and outside global variable 

into = "ragunath apoorva"
def myfunc():
   into = "raguuuuu"
   print("me " + into)
myfunc()
print("me " + into)


#------------------------------------------------------------------------------------------------------
#how to get datatype 

x = 456
print(type(x))

#-------------------------------------------------------------------------------------------------------
#Looping an string 

for x in "banana":
     print(x)

     #looping an string 

for x in "raguuuuu":
   print(x) 

#---------------------------------------------------------------------------------------------------------

#string in length
around = "timesofindia"
print(len(around))
print(around[3]) 

#----------------------------------------------------------------------------------------------------------

#check string 
x = "types of the dataasss"
print( "types"  in x) 

#----------------------------------------------------------------------------------------------------------
#if else statement 
x = "times of the india and tamilnaduuu"
if "times" in x:
   print("yesss") 
else:
   print("No")

#-----------------------------------------------------------------------------------------------------------
#modify string
#change an the string 

A = "timesss of tamilanduuu"
print(A.upper())

A = "Timesss oD " 
print(A.lower())

#------------------------------------------------------------------------------------------------------------
#replacing an the letter 
A = "times of the letterr" 
print(A.replace( "t" , "T"))

#------------------------------------------------------------------------------------------------------------
print(23 == 34)
print(67 < 78)
print(678832765 == 987678790)


#-------------------------------------------------------------------------------------------------------------
ARR = "times of indiaa"
if "times " in ARR:
      print("printed")                #if else statement 
else:
     print("nott printedd") 

#--------------------------------------------------------------------------------------------------------------
#boolean 
a = 56
b = 6890

if a == b:
    print("truthh")
else:
    print("nopeee")

#-----------------------------------------------------------------------------------------------------------------
print(bool("kenthhhh"))
print(bool("tyfsdbb"))       #boolean always an true 
print(bool(90))

#---------------------------------------------------------------------------------------------------------------
#some of the false statement 
print(bool(0))
print(bool())

x = {}
print(bool(x))
#---------------------------------------------------------------------------------------------------------------
def myfunction() :
    return True    #return a bool function
print(myfunction()) 

--------------------------------------------------------------------------------------------------------------------
#series in pandas 
import pandas as pd
data = pd.Series([100 , 299 , 3888 , 377777, 763822, 78 , 8932])
print(data)  


#dataframes 
datas = {
    'names' :["raguuu ","apoorva" , "suresj"],
    'ages' :[67 , 8 , 9 ],
    'places' : ["ilanjiii ", "sengottai" , "tenkasi"]
}

df = pd.DataFrame(datas)
print(df)

