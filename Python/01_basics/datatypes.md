  ctrl+/ = # (in python): to write comment , This shortcut is used in all programming languages and according to language it detect itself and use accordingly

Object Types / Data Types
--------------------------

Number : 1234 , 3.1415 , 3+4j , 0b111 , Decimal() , Fraction() //is tarah ka method bhi milta hai Number me

String : 'spam' , "Bob's" , b'a\x01c' , u'sp\xc4m'

List :[1, [2, 'three'], 4.5] ,list(range(10))

-list k methods bhi hote hai 
-list k ander indexing 0 se start hoti hai , 
-list me Brackets hote hai

Tuple : (1, 'spam' , 4 , 'U') , tuple('spam') , namedtuple
-Yaha Parenthesis ka use krte hai

Dictionary : {'food':'spam' , 'taste':'yum'}, dict(hours=10)
 
-Dictionary me Braces ka use krte hai ,
-yaha value 0 se suru nhi hoti har ak item ka ak index hota hai or us index ka naam aap khud de sakte ho 
-yaha key value pair hota hai

Set : set('abc'),{'a','b','c'}
-set sirf unique values rakhta hai , cheezo ko repeat nhi krta 

//[] : Brackets
  () : Parenthesis 
  {} : Curly Braces

File : open('eggs.txt'),opeen(r'C\ham.bin','wb')  

Boolean : True , False

None : None

Advance : Decorators, Generators, Iterators, MetaProgramming

Functions , modules , classes

In Terminal Write
-----------------
power ko dikhane k liye we use ** like 2 ** 100 means 2 to the power 100

import math krne k baad ham math dot krke access kr sakte hai like math.pi then we will get 3.145926

similarly import random krke random.random() se ak random value milegi like 0.8335743

random.choice([1,2,3,4,5]) to koi bhi value randomly de dega

STRING
------

username = "chaiaurcode"
len(username) // yaha length method hai jisme variable paas kiye to uska length bataya or output me 11 diya .

username[0]
output:'c' //string bhi internally list ki tarah treat kiya jata hai

agar ham username[0] = 'A' assign krte hai to error aayega kyuki string immutable hota hai usi me i.e exitising me aap change nhi kr sakte ,naya hi define krna padega apko

username[-1]   output: 'e' // piche se count krna suru kr dete hai
username[1:3]  output: 'ha' // matlab index no. 1 se 3 tak but 3 wala include nhi hoga

dir(username) method me hame bahot kuch milta hai, inse ham help le sakte hai

LIST
----

// python k ander array ko bhi list kaha agya hai kyuki list or array dono square bracket me define hote hai

mylist = [123, "chai", 3.14]
mylist krke access kroge to [123, "chai", 3.14] ye output aayega

len(mylist) ,  output: 3 
mylist[0] , output:123
mylist[-1] , output:3.14

DICTIONARY
----------

myD = {'one':'lemon' , 'two':'ginger', 'comic':'naagraj'}
ab myD access krne per output: {'one':'lemon' , 'two':'ginger', 'comic':'naagraj'} ye aayega

myD['comic'] , output:'naagraj'
myD['comics'] , output:KeyError yani aisi koi value exist hi nhi krti dictionary me 

TUPLE
-----
myTup = (1,2,4)
myTup[0] , output: 1
len(myTup) , , output: 3

