def solution(A): 
  #Sort the array in ascending order 
  A.sort() 

  #Check each group of three consecutive values 
  for i in range(len(A) - 2):

    #Check if the three values form a triangle 
    if A[i] > 0 and A[i] + A[i + 1] > A[i+ 2]: 
      return 1 

  # No triangular triplet was found 
  return 0 
  
