def missingnum(arr):
    
    n=len(arr)
    n=n+1
    total_sum=(n*(n+1))//2
    sum=0
    for i in range(len(arr)):
        sum+=arr[i]
    return total_sum-sum
arr=[1,2,5,4,7,3]
print(missingnum(arr))