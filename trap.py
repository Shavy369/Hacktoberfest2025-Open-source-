def trap(height: list[int]) -> int:
    if not height:
        return 0

    left, right = 0, len(height) - 1
    left_max, right_max = height[left], height[right]
    trapped = 0

    while left < right:
        if left_max < right_max:
            left += 1
            left_max = max(left_max, height[left])
            trapped += left_max - height[left]
        else:
            right -= 1
            right_max = max(right_max, height[right])
            trapped += right_max - height[right]

    return trapped


# Example Run
if __name__ == "__main__":
    height = [4,2,0,3,2,5]
    print("Trapped Water:", trap(height))  # Output: 9
