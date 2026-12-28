class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        # i = 0 
        # j = i + k 
        # while j < len(nums):
        #     if nums[i] == nums[j]:
        #         return True 
        #     i += 1
        #     j = i + k 
        # return False 
        # seen = {}
        # for i , j in enumerate(nums):
        #     if j in seen and i - seen[j] <= k:
        #         return True 
        #     seen[j] = i
        # return False
        seen = set()
        for i , j in enumerate(nums):
            if j in seen:
                return True 
            seen.add(j)

            if len(seen) > k:
                seen.remove(nums[i - k])
        return False 