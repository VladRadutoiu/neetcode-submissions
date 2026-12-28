class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        def binary_search(arr, low, high, x):
            print(low, high)
            if high >= low:
        
                mid = (high + low) // 2

                print(mid)

                if arr[mid] == x:
                    return mid
                
                if arr[low] <= arr[mid]:
                    if x > arr[mid] or x < arr[low]:
                        return binary_search(arr, mid + 1, high, x)
                    else:
                        return binary_search(arr, low, mid - 1, x)
                else:
                    if x < arr[mid] or x > arr[high]:
                        return binary_search(arr, low, mid - 1, x)
                    else:
                        return binary_search(arr, mid + 1, high, x)
        
            else:
                return -1

        return binary_search(nums, 0, len(nums) -1, target)

        