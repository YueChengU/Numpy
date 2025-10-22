#!/usr/bin/env python
# coding: utf-8

# In[2]:


# Question 1: Import numpy as np and print the version number.
import numpy as np
#Use .__version__ atrribute to print the version of the numpy
print(np.__version__)


# In[4]:


#Question 2: Create a 1D array of numbers from 0 to 9.
#Use the array() build-in function to create an array
#Could also define the list x = [0,1,2,3,4,5,6,7,8,9], then cast it to an array with arr_1d = np.array(x)
arr_1d = np.array([0,1,2,3,4,5,6,7,8,9])
#Call the array created to check
print(arr_1d)


# In[15]:


#Question 3: Import a dataset with numbers and texts keeping the text intact in python numpy.
#Since the dataset was provided with a website address, I would like to import it with the help from other library
from urllib.request import urlopen
#Open the link and fetch the data
url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
response = urlopen(url)
#Looking at the dataset, it seems that the first four columns are float with 1 decimal and the 5th column is strings, will define the data structure first incase numpy tried converting the texts into numbers
dtype = [('C1', 'f4'), ('C2', 'f4'), ('C3', 'f4'), ('C4', 'f4'), ('C5', 'U20')] #Set the first 4 columns as 4-byte float and last one as string (max 20 chars)
#For mixed type data, will use genfromtext() to load the data
arr_3 = np.genfromtxt(response, delimiter = ',', dtype = dtype)#Separate each column with comma, there's no header for the data so make sure numpy do not automatically set the first line as the header
#Check the first 10 rows:
print(arr_3[:9])


# In[22]:


#Question 4: Find the position of the first occurrence of a value greater than 1.0 in petalwidth 4th column of iris dataset.
#Keep using the data set loaded from question 3
#Using mask to filter for the value
mask = arr_3['C4']>1.0
#arr_3[mask] contains all rows that have value greater than 1.0 in 4th column
#Use the .where() function in numpy to get the indexes of the rows the meet the condition and find the first index, which is the row number of the first occurance
#.where() retures all index information of the rows that meet the condition, then use [0][0] to fetch the row indexes then first index in the rows.
first_occure = np.where(mask)[0][0]
print(f'The first occurrence of value greater than 1.0 in petalwidth 4th column is at index {first_occure} row')


# In[31]:


#Question 5: From the array a, replace all values greater than 30 to 30 and less than 10 to 10.
#input: generate the array of numbers
np.random.seed(100)
a = np.random.uniform(1,50, 20)
#Check the array before:
print(a)


# In[32]:


#Using mask to filter the elements then replace those with True boolean value
mask1 = a > 30
a[mask1] = 30
mask2 = a < 10
a[mask2] = 10
#Check again:
print(a)


# In[ ]:




