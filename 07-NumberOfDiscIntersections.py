def solution(A):
    n=len(A)
    # initialize 2 arrays - one represents the farthest left point of each disc, and one for the farther right points
    starts=[]
    ends=[]

    for i in range(n):
        starts.append(i-A[i]) # discs are centered at i, so subtract radius for farthest left
        ends.append(i+A[i]) # add radius for farthest right
    # sort each array
    starts.sort()
    ends.sort()

    count=0 # initialize a counter
    k=0
    for j in range(n): # for each disc index
        while ends[k]<starts[j]: # each disc with an end before the start of disc j should not be counted
            k+=1
        count+=j-k # count whichever discs start at or after the start of disc j by subtracting k
        if count>10_000_000: # return -1 if more than 10 million intersection (problem stated this)
            return -1
    return count