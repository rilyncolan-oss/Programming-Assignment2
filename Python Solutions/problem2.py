def solution(A): 
  # Sort the array in ascending order 
  A.sort() 

  # Product of the three largest numbers 
  product1 = A[-1] * A[-2] * A[-3] 

  # Product of the two smallest and the largest numbers 
  product2 = A[0] * A[1] * A[-1] 

  # Return whichever product is larger 
  return max(product1, product2) 
