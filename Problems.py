# if there are N people in a room and everyone shakes hands with everyone else excactly once,calculate the total number handshakes. 
# n= int(input("Enter the number:"))
# number = n * (n-1) // 2
# print(number)










# A company manufactures two wheeler and four wheeler.Find the number of two wheelers and four wheelers.print INVALID INPUT if the value cannot represent vombination of vehicles.
# v = int(input("Enter total vehicles:"))
# w = int(input("Enter total vehicles:"))
# if w < 2 or w > 4 *v or w % 2 !=0:
#     print("INVALID INPUT")
# else:
#     TW = (4 * v - w)//2
#     FW = (w-2*v)// 2
#     print("Two-wheelers:", TW)
#     print("Four-wheelers:",FW)











#Two sum, nums=[2,7,8,4] ,target=12 ,Expect output=[2,3]
# Two sum leetcode problem solution

# nums=[2,7,8,4,11]
# a=12
# class Solution(object):
#     def twoSum(self, nums, target):
#         for i in range(len(nums)):
#             for j in range(i + 1, len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]

        #    Another approach

# class Solution(object):
#     def twoSum(self, nums, target):
        
#         seen = {}

#         for i in range(len(nums)):
#             complement = target - nums[i]

#             if complement in seen:
#                 return [seen[complement], i]

#             seen[nums[i]] = i











# Reverse String
# Two sum leetcode problem solution ,#344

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

                                             






























































