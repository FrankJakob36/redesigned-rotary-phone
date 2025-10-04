# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):


    if not (numbers):
        return None
    else:
        return max(set(numbers), key= numbers.count)
    

#base case
integers=(1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4)

result= most_frequent(integers)

print(result)





    # Your code here
    

"""
Time and Space Analysis for problem 1:
- Best-case:O(n)
- Worst-case:O(n^2)
- Average-case:O(k*n)
- Space complexity:O(k or n)
- Why this approach? I chose this approach because the average user isnt going to input billions of numbers into a list and put it into this program. This is for groups of maybe one hundred to one thousand numbers.
- Could it be optimized? It definitely can be, after looking over it again I could definitely use a dictionary to count and loop through the list once which only takes O(n) time. Then find the key to the dictionary with the highest value.
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    nums=list(dict.fromkeys(nums))
    return nums



vars=(1,2,3,3,4,4,5,6,7,7)

rem=remove_duplicates(vars)

print(rem)

   


    

"""
Time and Space Analysis for problem 2:
- Best-case:O(n)
- Worst-case:O(n)
- Average-case:O(n))
- Space complexity:O(n)
- Why this approach?: The dictiopnary method as opposed to a loop is more efficent because everything is done at once, since dict.fromkeys removes duplicates and maintains order. It can also be convertted back to a set. This requires way less than a potential 10 minute loop.
- Could it be optimized? No I dont think it can be since every item will be looked at atleast once.
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    seen = set()

    pairs=[]

    for num in nums:
        complement= target-num

        if complement in seen:
            pairs.append((complement, num))

            seen.add(num)

    return pairs


"""
Time and Space Analysis for problem 3:
- Best-case:O(n) Iterates through whole list once
- Worst-case:O(n) Iterates through list exactly once
- Average-case:O(n)
- Space complexity:O(n)
- Why this approach? This is a lot more efficient than a nested loop/brute force method. 
- Could it be optimized?The O(n) time complexity is definitely the ideal choice here.
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n, initial_capacity=4):
    """
    Simulates adding n items to a list, showing resizing.
    """
    capacity = initial_capacity
    size = 0
    
    print(f"Starting with capacity: {capacity}")
    
    for i in range(n):
        # Check if the list is full
        if size == capacity:
            # Simulate doubling the capacity
            new_capacity = capacity * 2
            print(f"  -> Resizing from {capacity} to {new_capacity} when adding item {i + 1}")
            capacity = new_capacity
        
        # Add the new item
        size += 1
        print(f"Added item {i + 1}, current size: {size}")

# Example
add_n_items(10)

"""
Time and Space Analysis for problem 4: 
- When do resizes happen? The resize is going to happen when the list is full. The event becomes less frequent as the list grows since it doubles everytime.
- What is the worst-case for a single append? The worst case happens during a resize. Adding one more item to a full list , which then requirews creating a new list copying everything over.
- What is the amortized time per append overall? The amortized time overall is O(1) In rare cases O(k)
- Space complexity:O(n)
- Why does doubling reduce the cost overall? Everytime you double you will need to resize less and less frequently.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    # This list will store our results.
    totals = []
    # This variable keeps track of the sum as we iterate.
    current_sum = 0
    
    # Loop through each number in the input list.
    for num in nums:
        # Add the current number to our running sum.
        current_sum += num
        # Append the new running sum to our results list.
        totals.append(current_sum)
        
    return totals

# Example:
print(running_total([1, 2, 3, 4]))


"""
Time and Space Analysis for problem 5:
- Best-case:O(n)
- Worst-case:O(n)
- Average-case:O(n)
- Space complexity:O(n)
- Why this approach?It is simple and readable, a highly efficient single pass solution. 
- Could it be optimized?The O(n) solution is optimal here.
"""
