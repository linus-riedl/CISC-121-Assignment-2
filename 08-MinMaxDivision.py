def solution(K, M, A):
    low = max(A) # the lowest possible large sum is having each element in its own block, where the highest element in the large sum
    high = sum(A) # the highest possible large sum is having all elements in one block

    # perform binary search to find the lowest possible amount of blocks
    while low<high:
        mid=(low+high)//2
        blocks = 1
        current_block_sum = 0
        for x in A:
            if current_block_sum+x>mid: # if this block's sum would become greater than mid by adding x
                blocks+=1 # move to the next block
                current_block_sum=x # start at x on the next block
            else:
                current_block_sum+=x # add to the current sum
        # binary search conditions
        if blocks<=K:
            high = mid
        else:
            low = mid+1
    return low # return the lowest possible sum