def solution(A): 
  # Set pointers at both ends of the sorted array 
  left = 0 
  right = len(A) - 1
  
  # Count the numbers of distinct absolute values
  count = 0 
  
  while left <= right: 
    # Find the largest absolute value at either end 
    value = max(abs(A[left]), abs(A[right]))
    
    # Count this distinct absolute value 
    count += 1 
    
    #skip all matching absolute values on the left 
    while left <= right and abs(A[right]) == value: 
    right -= 1 

  return count 
