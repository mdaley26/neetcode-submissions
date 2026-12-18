class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # array of ints in increasing order
        # return indices of two numbers that add to target and second index is greater than first index
        # 1 indexed
        
        # num1 + num2 = target and index1 < index2 so second number comes after first number
        # i dont really understand why the second condition is important at all because its an increasing array anyway
        # we cant use a dictionary like we did in two sum
        # but now we have a sorted array
        # 
        # we know 3-1 = 2, so we can keep left pointer on 1 and move right pointer until we get past 2
        # once we get past 2 move left pointer up and make sure target/2 > left pointer


        l, r = 0, len(numbers)-1
        while True:
            if numbers[l] + numbers[r] == target:
                return [l+1, r+1]
            elif target - numbers[l] < numbers[r]:
                r -= 1
            elif target - numbers[l] > numbers[r]:
                l += 1
