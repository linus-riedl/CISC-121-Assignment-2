def solution(M, A): # M is not needed in this solution because a set is used
    n = len(A)
    front = 0 # we will use the "caterpillar method". being with front=0
    distincts = 0 # count distinct slices
    seen = set() # will store values in slices

    for back in range(n): # back will start at 0 and end at the length of A
        while front<n and A[front] not in seen: # while the front is a distinct value
            seen.add(A[front]) # add front to the "seen" set
            front += 1 # move the caterpillar up one

        # anything between front and back (inclusive) was a distinct slice
        distincts += front-back

        if distincts > 1_000_000_000: # problem said to check this
            return 1_000_000_000

        seen.remove(A[back]) # back will move up next iteration, so remove this value

    return distincts # return number of distinct slices