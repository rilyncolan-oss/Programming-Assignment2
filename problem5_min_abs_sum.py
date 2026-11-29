def solution(A):
  # Sort the array in ascendiing order 
  A.sort()

  # Set two pointers at opposite ends 
  left = 0
  right = len(A) - 1 

  # Store the smallest absolute sum found 
  minimun = float('inf')

  while left <= right: 
    # Calculate the sum of the two selected values 
    total = A[left]  + A[right]

    # Update the minimun absolute sum 
    minimum = min(minimum, abs(total))

    # If the sum is zero, it is the smallest possible 
    if total == 0: 
      return 0

    # Move the left pointer if the sum is negative 
    elif total < 0: 
      left += 1 

    # Move the right pointer if the sum is positive 
    else: 
      right -= 1 

  return minimum 

