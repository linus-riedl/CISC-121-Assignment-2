def solution(A, B, C):
    n=len(A) # could use be too, they are same
    m=len(C)

    low=1 # minimum of 1 plank needed to nail all planks
    high=m+1 # assigning m+1 allows low to go up to m (all nails), because we return low at the end

    while low<high:
        mid=(low+high)//2 # find midpoint for binary search: it represents how many nails get used sequentially
        # make a prefix sum which represents the amount of nails at each position. length is 2*m+1 because constraints state each element is between this range
        pre = [0] * (2 * m + 1)
        for i in range(mid):
            pre[C[i]] = 1 # add a 1 wherever the nails up to mid are placed
        for i in range(1, 2 * m + 1):
            pre[i] += pre[i - 1] # finish creating the array
    
        enough_nails=True # initialize a flag
        for k in range(n): # check each plank
            if pre[B[k]] - pre[A[k] - 1] == 0: # if there are no nails inside the plank
                enough_nails = False # then, mid doesn't work
                break

        if enough_nails: # if this solution works, set high to mid and go again if necessary
            high = mid
        else: # otherwise, update low
            low = mid + 1

    if low <= m: #if the solution is under m, return it
        return low
    return -1 # otherwise it is impossible