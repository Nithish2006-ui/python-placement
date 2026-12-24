# print("hello world")

##### 1 to 100 even numers
# for i in range(2,101,2):
#  print(i,end=" ")

##### 1 to 100 Odd numers
# for i in range(1,101,2):
#  print(i,end=" ")



##### Add Two numbers
# a= 10
# b=38
# sum=a+b
# print(sum)


##### Check even or odd
# n = int(input("enter tne number"))
# if n % 2 == 0:
#     print("even")
# else:
#     print("odd")  


##### Check odd or even
# n = int(input("enter the number :"))
# if n % 2 != 0:
#     print("odd")
# else:
#     print("even")


##### Find the  Greatest of two numbers
# num1 = int (input("enter the number :")) 
# num2 = int (input("enter the number :"))
# if (num1 > num2):
#     print("num1 is greater")
# else:
#     print("num2 is greater")


##### Find factorical of a Number
# n = int(input("enter the number : "))
# a = 1
# for i in range(1,n +1):
#     a = a*i
#     print(a)



# a=input()
# b=input()
# c=input()
# print("My name is:",a)
# print("My age is:",b)
# print("My adderess is:",c)


# a=2
# b=3
# c=4
# d=a*b*c
# e=a+b+c
# f=d/e

# print(f)



# name=input("Enter the name:")
# score=int(input("Enter the score:"))
# department=input("Enter the department:")
# a=score/10
# print("my name is:",name)
# print("My score is:",a,"/10")
# print("My department is:",department)




# meghna=input()
# if(meghna == "Died"):
#     print("Surya meets Priya")
# else:
#     print("Surya weds Meghna")




# mark=int(input())
# if(mark>35):
#     print("Pass")
# else:
#     print("Fail")



# income=int(input("income:"))
# if(income>7000):
#     print("scholarship is available")
# else:
#     print("scholarship not eligible")

# number=int(input())
# if(number % 3 == 0 and number % 5 == 0):
#     print("Yes")
# else:
#     print("No")



# a=int(input("Enter the score:"))
# if(a<35):
#     print("poor student")
# if(a>35 and a<70):
#     print("Avreage student")
# if(a>70):
#     print("Good student")


# a=int(input("Enter the score:"))
# if(a<35):
#     print("poor student")
# elif(a>35 and a<70):
#     print("Avreage student")
# elif(a>70 and a<100):
#     print("Good student")
# else:
#     print("invalid input")



# a=int(input("Enter the number:"))
# b=int(input("Enter the number:"))
# opertion=input("add/sub/mul/div:")
# if(opertion=="add"):
#     print(a+b)
# elif(opertion=="sub"):
#     print(a-b)
# elif(opertion=="mul"):
#     print(a*b)
# elif(opertion=="div"):
#     print(a/b)
# else:
#     print("invalid operation")



# score  = int(input(("Enter the number:")))
# if(score>=70):
#     name = input ("Enter your name:")
#     age = input ("Enter your age:")
#     print("you are eligible")
# else:
#     print("you are not eligible")


# salary=int(input("Enter the number:"))
# age=int(input("Enter the age:"))
# if(salary>=20000 or age<=25):
#     a=int(input("Loan amount:"))
#     if(a>=50000):
#         print("maximum amount is 50000")
#     else:
#         print(" Eligible")
# else:
#     print("Not Eligible")


# prime number

# n=int(input("Enter the number:"))
# count=0
# for i in range(1,n+1):
#     if n % i == 0:
#         count = count + 1 
# if count == 2:
#     print("Prime Number")
# else:
#     print("Not Prime Number")



# largest element 
# numbers =[20,40,15,62,34]
# numbers.sort()
# print("second_number",numbers[-2])



# n=int(input("Enter days:"))
# a=n*24
# print("total hours=",a)


# a=int(input("Enter  length:"))
# b=int(input("Enter  breadth:"))
# c=a*b
# print("Area=",c)



# a=int(input("Enter the mark:"))
# b=int(input("Enter the mark:"))
# c=int(input("Enter the mark:"))
# d=int(input("Enter the mark:"))
# e=int(input("Enter the mark:"))
# f=a+b+c+d+e
# g=f/5
# if g < 35:
#     print("Additional class is required")
# else:
#     print("you are good to go")


#Tables
# for i in range(1,11):
#     print(i,"x3=",i*3)

    
# a=int(input("Enter the number:"))
# b=int(input("Enter the number:"))
# for i in range(a+1,b):
#     print(i)

# for i in range(1,11,):
#     if i % 2 == 0:
#         print(i)


# count = 0
# for i in range(1,11):
#     if (i % 2 == 0):
#         count = count + 1
# print(count)



# e_count = 0
# o_count = 0
# for i in range(1,11):
#     if( i % 2 == 0):
#         e_count = e_count + 1
#     else:
#         o_count = o_count +1
# print(e_count)
# print(o_count)


# count = 0
# for i in range(1,101):
#     if(i % 3== 0 and i % 5== 0):
#         count = count + 1
# print(count)
    


# n=int(input("Enter the number:"))
# if(n>0):
#     print("positive")
# else:
#     print("Zero or Negative")

# n=int(input("Enter the number:"))
# if(n>=40):
#     print("pass")
# else:
#     print("fail")


#Write a Python program to find the second-largest distinct number in a list. 
# Example: Input: [10, 5, 20, 8, 20, 15]
# Output: 15
# n=[10,5,20,8,20,15]
# a=set(n)
# if len(a)<2:
#     print("NO second largest number")
# else:
#     a.remove(max(a))
#     print(max(a))




#Not using build in function

# nums = [10, 5, 20, 8,20,15]

# largest = nums[0]
# second = None

# for n in nums:
#     if n > largest:
#         second = largest
#         largest = n

#     elif n < largest:
#         if second == None or n > second:
#             second = n

# if second == None:
#     print("No second largest number")
# else:
#     print("Second largest:", second)



# n=int(input("Enter the number:"))
# if n % 2 == 0:
#     print("even")
# else:
#     print("odd")


# a=int(input())
# b=int(input())
# if (a>b):
#     print(a)
# elif(b>a):
#     print(b)
# else:
#     print("Equal")



# a = int(input())
# b = int(input())
# c = int(input())

# if a >= b and a >= c:
#     print(a)
# elif b >= a and b >= c:
#     print(b)
# else:
#     print(c)



# #Reverse the string
# a=input()
# b=""
# for c in a:
#     b=c + b
# print(b)




# fibonacci series
# a=0
# b=1
# for i in range(10):
#       print(a,end=" ")
#       a,b=b,a+b
    

# leaf year 
# n =int(input("Enter the year: "))
# if n % 4 == 0:
#     print("leap year")
# else:
#     print("Not leap year")


# a=10
# b=20
# a,b=b,a
# print(a)
# print(b)


#To find sum of Digits and to check the given number is palindrone or Not
# a=input()
# b=input()
# c=input()
# d=a+b+c
# sum=(int(a)+int(b)+int(c))
# print("Enter the number:",d)
# print("The sum of digits:",sum)
# p = c+b+a
# if p == d :
#     print (" palindrone")
# else:
#     print("Not palindrone")




# sum of digits
# n=int(input("Enter the number:"))
# total = 0
# while n > 0:
#     digit = n % 10
#     total = total + digit
#     n = n // 10
# print ("sum of digits:",total)




#fibonacci series
# n = int(input("Enter the Number:"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     a,b=b,a+b




#palidrome
# n= (input())
# n = n.replace(" ","").lower()
# if n == n[::-1]:
#     print("palidrome")
# else:
#     print("not a palidrome")



# move all zeros to the end 
# arr=[2,6,0,8,0]
# j= 0
# for i in range(len(arr)):
#     if arr[i] != 0:
#         arr[j],arr[i] = arr [i],arr[j]
#         j = j + 1
# print(arr)



# nums=[2,7,11,15]
# a=9
# for i in range ( len(nums)):
#     for j in range(i + 1, len(nums)):
#         if nums[i] + nums[j] == a:
#             print([i,j])
       


# a=[]
# print("Enter 10 number:")
# for i in range(5):
#     num=int(input("Enter num="+str(i+1)))
#     a.append(num)
# print(a)
# sum=0
# for i in a:
#     sum=sum+i
# print(sum)




# for i in range(1,8):
#     print(i)




# for i in range(1,5):
#     print(i*i*i)




# for i in range(1,6):
#     for j in range(1,3):
#         print(j,"Apple")





# for i in range(1,3):
#     print("Week :",i)
#     for j in range(1,4):
#         print("Day:",j)


# for i in range(1,5):
#     print()
#     for j in range(1,i+1):
#         print(j,end=" ")
  

# for i in range(1,5):
#     print()
#     for j in range(1,i+1):
#         print("*",end=" ")



# i=10
# while(i<201):
#     print(i,end=",")
#     i=i+10



# i=10
# while(i>0):
#     print(i,end=" ")
#     i=i-1



# n= int(input("Enter the number:"))
# a=1
# for i in range(1,n+1):
#     a=a*i
#     print(a)

# i=3
# a=1
# while(i>0):
#     a=a*i
#     i=i-1
# print(a)
   


# a=[10,20,30,40,50]
# a.insert(5,60)
# print(a)




# def evenorodd(n):
#     if(n%2==0):
#         print("Even")
#     else:
#         print("odd")
# a=int(input("Enter the number:"))
# evenorodd(a)



# def passorfail(n):
#     if n >35  :
#         print("Pass")
#     else:
#         print("fail")
# a=int(input("Enter the number:"))
# passorfail(a)



# def printrange(a,b):
#     for i in range(a,b):
#         print(i)
# x=int(input("Enter the number:"))
# y=int(input("Enter the number:"))
# printrange(x,y)



# class laptop:
#     price=0
#     processor=""
#     Ram=""
# hp=laptop()
# dell=laptop()
# hp.price=70000
# hp.processor="i7"
# hp.Ram="64GB"

# dell.price=60000
# dell.processor="i7"
# dell.Ram="64GB"

# print(hp.price)








# Inheritance

# class Animal():
#     def sound(self):
#         print("Animal makes a sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# class Bird(Animal):
#     def sound(self):
#         print("Birds Sing")

# d=Bird()
# d.sound





# class shape():
#     def area(self):
#         return 0

# class rectangle(shape):
#     def area(self):
#         l=10
#         b=20
#         print(l*b)


# d=rectangle()
# print(d.area())



# my_string = "hello"
# my_string[1] = "a"
# print(my_string)



# my_tuple = (1, 2, 3, 4, 5)
# print(my_tuple[-3:])


# my_dict = {'a': 1, 'b': 2, 'c': 3, }
# result = my_dict.get('d', 'Not Found')
# print(result)


# list = [1, 2, 3]
# list.pop()
# print(list)



# my_dict = {'a': 1, 'b': 2, 'c': 3}
# result = 'b' in my_dict
# print(result)


# my_set = {1, 2, 3, 4, 5}
# result = my_set.discard(3)
# print(result)





# text = "python programming"

# # .find() returns -1
# print(text.find("java"))   # Output: -1

# # .index() raises ValueError: substring not found
# print(text.index("pro"))



# my_string = "APPLE"
# result = my_string.count("P")
# print(result)


# my_tuple = (1, 2, 3, 4, 5,6,7,8,9)
# result = my_tuple.index(7)
# print(result)




# count=0
# for i in range(1,11):
#     if(i % 2 == 0):
#         count=count+1
# print(count)



# total = 0

# for i in range(5):
#     num = int(input("Enter a number: "))
#     total = total + num

# average = total / 5

# print("Sum =", total)
# print("Average =", average)



# my_list = [1, 2, 3, 4]
# my_list[1:4] = [5, 6]
# print(my_list)




# def findpassorfail(a):
#     if a > 35:
#         print("pass")
#     else:
#         print("fail")
# a=int(input("Enter the mark:"))
# findpassorfail(a)


# def printtrange(a,b):
#     for i in range(a,b):
#         print(i)
# a=int(input("Enter the mark:"))
# b=int(input("Enter the mark:"))
# printtrange(a,b)


# class laptop:
#     price=0
#     processor=""
#     ram=""
# hp=laptop()
# dell=laptop()
# lenovo=laptop()

# hp.price=50000
# hp.processor="i5"
# hp.ram="512"

# dell.price=50000
# dell.processor="i7"
# dell.ram="64"

# print(hp.price)
# print(dell.ram)


# var = "James" * 2  * 3
# print(var)


# print('Python' * 2 + ' is fun')

# listOne = [20, 40, 60, 80]
# listTwo = [20, 40, 60, 80]

# print(listOne == listTwo)
# print(listOne is listTwo)





# result = True and False
# print(result)


# for i in range(1, 5):
#     print(i)
# else:
#     print("this is else block statement" )



# import dis

# def add(a, b):
#     return a + b

# dis.dis(add)      



# n = int(input())
# if n % 2 != 0:
#     print("weird")
# elif n >=2 and n<=5:
#     print("Not weird")
# elif n>=6 and n<=20:
#     print("werid")
# else:
#     print("Not weird")
    



# class Solution(object):
#     def twoSum(self, nums, target):

#         for i in range(len(nums)):

#             for j in range(i + 1, len(nums)):

#                 if nums[i] + nums[j] == target:

#                     return [i, j]
# nums = [2, 7, 11, 15]
# target = 18

# obj = Solution()
# a = obj.twoSum(nums,target)
# print(a)







# import numpy
# n, m = map(int, input().split())
# my_array = numpy.array([input().split()] , int)
# for _ in range(n):
#     print(numpy.transpose(my_array))
#     print(my_array.flatten())




# class Solution(object):
#     def twoSum(self, nums, target):
        
#         seen = {}

#         for i in range(len(nums)):
#             complement = target - nums[i]

#             if complement in seen:
#                 return [seen[complement], i]

#             seen[nums[i]] = i




# def factorail(x):
#     if x ==1:
#         return 1
#     else:
#         return(x*factorail(x-1))
# n=int(input())
# print("The factorial",factorail(n))




# class Solution(object):
#     def reverseString(self, s):

#         left = 0
#         right = len(s) - 1

#         while left < right:

#             s[left], s[right] = s[right], s[left]

#             left += 1
#             right -= 1
# s = ["h", "e", "l", "l", "o"]
# obj=Solution()
# obj.reverseString(s)
# print(s)






# class add:
#     def sum(self,a,b):
#         self.sum=a+b

# a=int(input())
# b=int(input())
# obj=add()
# obj.sum(a,b)
# print(obj.sum)


# class Solution:
#     def reverseString(self, s: list[str]) -> None:
#         """
#         Do not return anything, modify s in-place instead.
#         """
#         l=0
#         r=len(s)-1
#         while l < r:
#             s[l],s[r] = s[r],s[l]
#             l = l + 1
#             r = r -1 
# a=['h','e','l','l','o']
# obj=Solution()
# obj.reverseString(a)
# print(a)

        















































































































































































































































































































































































































































































































































































































   