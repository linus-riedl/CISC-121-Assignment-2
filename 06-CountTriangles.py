def solution(A):
    ordered = sorted(A) # sort input from least to greatest
    n=len(ordered)
    count=0 # initialize counter

    for R in range(2,n): # start at 2 because in the first iteration, we need two indices that are lower (0 and 1) for P and Q
        P=0
        Q=R-1
        while P<Q: # while p<q<r, there is a chance of a valid triangle (it is already known that q<r because q=r-1 and q only decreases in the loop)
            if ordered[P]+ordered[Q]>ordered[R]:
                # then this is a valid triangle. also, every index past P until Q is also valid, so update counter to add Q-P valid triangles
                count+=Q-P
                Q-=1 # substract from Q and loop again if necessary
            else:
                P+=1 # increment P and check again if necessary

    return count