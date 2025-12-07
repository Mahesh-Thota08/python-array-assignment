#!/usr/bin/env python
# coding: utf-8

# ## Return the running sum of nums.

# In[1]:


def running_sum(nums):
    result = []
    total = 0
    for n in nums:
        total += n
        result.append(total)
    return result

print(running_sum([1, 2, 3, 4]))     
print(running_sum([1, 1, 1, 1, 1]))   
print(running_sum([3, 1, 2, 10, 1]))   


# ## Shuffle the Array

# In[2]:


def shuffle(nums, n):
    result = []
    for i in range(n):
        result.append(nums[i])       
        result.append(nums[i + n])  
    return result


print(shuffle([2,5,1,3,4,7], 3))          
print(shuffle([1,2,3,4,4,3,2,1], 4))       
print(shuffle([1,1,2,2], 2))              


# ## Kids With the Greatest Number of Candies
# 

# In[3]:


def kids_with_candies(candies, extraCandies):
    max_candy = max(candies)
    result = []

    for c in candies:
        result.append(c + extraCandies >= max_candy)

    return result

# Test cases
print(kids_with_candies([2,3,5,1,3], 3))     
print(kids_with_candies([4,2,1,1,2], 1))     
print(kids_with_candies([12,1,12], 10))  


# In[ ]:




