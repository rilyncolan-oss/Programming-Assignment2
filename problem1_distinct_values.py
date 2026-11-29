def solution(A): 
  # Create a set to store unique values 
  distinct = set() 

# Add each number to the set 
for number in A: 
  distinct.add(number)

# Return the number of unique values 
return len(distinct) 
