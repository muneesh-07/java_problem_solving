from collections import defaultdict
def ReverseArr(Ar):
    i=0
    temp = 0
    j=len(Ar)-1
    while(i<j):
        temp = Ar[i]
        Ar[i]= Ar[j]
        Ar[j] = temp
        i +=1
        j -=1
    return Ar

def RecReverse(Arr,i,j):
    if i<j:
        temp = Arr[i]
        Arr[i]= Arr[j]
        Arr[j] = temp
        return RecReverse(Arr,i+1,j-1)
    return Arr

def RevSinglePointer(Ar,i):
    if i >= len(Ar)/2:
        return Ar
    temp = Ar[i]
    Ar[i]= Ar[len(Ar)-i-1]
    Ar[len(Ar)-i-1] = temp
    return RevSinglePointer(Ar,i+1)

def StringPalindrome(s,i):
    if i>= len(s)/2:
        return True
    if s[i] != s[len(s)-i-1]:
        return False
    return StringPalindrome(s,i+1)
        
def Fibanaccio(N):
    if N == 0:
        return 0
    if N == 1:
        return 1
    return Fibanaccio(N-2) + Fibanaccio(N-1)

def hash():
    n = int(input())
    arr = []
    for i in range(n):
        temp = int(input())
        arr.append(temp)
    hash_dict = {}
    for i in range(n):
        hash_dict[arr[i]] = hash_dict.get(arr[i],0) + 1
    q = int(input())
    while(q):
        Temp = int(input())
        print("the Number of elements is " + str(hash_dict.get(Temp,0)))
        
def hashStr():
    s = 'abcdehabc'
    hash = [0]*26
    for i in range(len(s)):
       hash[ord(s[i]) - ord('a')] += 1
    q = int(input())
    while(q>0):
        Temp = input()
        print("The element count " + str(hash[ord(Temp)-ord('a')]))
        q -= 1

def FrequencyCount(arr):
    if len(arr)<=1:
        return arr
    max_num = max(arr)
    hash_dict = [0]*(max_num+1)
    for i in arr:
        hash_dict[i] += 1 
    return hash_dict

def RemoveDuplicate(Arr):
    i=0
    for j in range(len(Arr)):
        if Arr[j] != Arr[i]:
            Arr[i+1] = Arr[j]
            i += 1
    return i+1

def TwoSum(Arr,target):
    hash = {}
    for i in range(len(Arr)):
        if target - Arr[i] in hash:
            return [hash[target-Arr[i]],i]
        hash[Arr[i]] = i
    return []
def MoveZeroes(nums):
 
    i = 0
    for k in range(len(nums)):
        if nums[k] != 0:
            temp = nums[k]
            nums[k] = nums[0]
            nums[0] = temp
            break
    for j in range(1,len(nums)):
        if len(nums) == 1:
            return nums
        if nums[j] != 0:
            temp = nums[j]
            nums[j] = nums[i+1]
            nums[i+1] = temp
            i += 1  
    return nums

def LongestSubArrayK(Arr,k):
    Dict = {}
    Maxlen = 0
    S = 0
    for i in range(len(Arr)):
        S += Arr[i]
        if S == k:
            Maxlen = max(Maxlen,i+1) 
        rem = S -k
        if rem in Dict:
            Len = i - Dict[rem]
            Maxlen = max(Len,Maxlen)
        if S not in Dict:
         Dict[S] = i
    return Maxlen


def ReplaceSubstring(s):
    Dict = {'Q':0, 'R' :0,'E':0,'W': 0}
    for i in s:
        if i in Dict:
            Dict[i] += 1
    N = len(s)//4
    cnt =0
    for j in (Dict):
        if (Dict[j] == 0 and Dict[j] != N) or (Dict[j] == N and N>0):
            cnt += 1
    if cnt == 0:
        return 0
    else:
        return cnt
    
def maxSubArray(A):
    Sum = 0
    MaxSum = float('-inf')
    for i in range(len(A)):
        Sum += A[i]
        MaxSum = max(MaxSum, Sum)
        if Sum <0:
            Sum = 0
        
    return MaxSum
def MinArr(nums,target):
    l = 0
    MinLen = float('inf')
    Sum = 0

    for r in range(len(nums)):
        Sum += nums[r]

        while Sum >= target:  # ✅ Fix: Shrink window for `Sum >= target`
            MinLen = min(MinLen, r - l + 1)
            Sum -= nums[l]
            l += 1

    return MinLen if MinLen != float('inf') else 0 

def SumSub(nums,k):
    pre = defaultdict(int)
    pre[0] = 1
    count = 0
    Sum = 0
    for i in range(len(nums)):
        Sum += nums[i]
        rem = Sum-k
        count += pre[rem]
        pre[Sum] += 1
    return count

def Continous_Sub_Sum(Arr,k):
    pre = {}
    for i in range(len(Arr)):
        for j in range(len(Arr)):
            Sum = 0
            for k in range(i,j+1):
                Sum += Arr[k]
            if Sum >= k or Sum % k ==0:
                pre[i] = Sum
    for i in pre:
        print(i)

def Alternate(nums):
    a = []
    a.append(nums[0])
    for i in range(1,len(nums)):
        if i %2 == 0:
            a.append(nums[i])
    return a
def Factorial(N):
    if N==0:
        return 1
    if N ==1:
        return
    return N+Factorial(N-1)

def Missing(nums):
    Maxi = max(nums)
    Sum =0
    Fact = Factorial(Maxi)
    for i in range(len(nums)):
        Sum += nums[i]
    return Fact - Sum

def BuySell(Arr):
    buy = Arr[0]
    profit = 0
    for i in range(1,len(Arr)):
        if Arr[i] <buy:
            buy = Arr[i]
        elif Arr[i] - buy > profit:
            profit = Arr[i] - buy
    return profit
def CountPairs(Arr):
    Count = 0
    for i in range(len(Arr)):
        for j in range(i+1,len(Arr)):
            if (Arr[i] + Arr[j])%2 == 0:
                Count += 1
    return Count
                
def LargestOddStr(S):
    St = ""
    if int(S) %2 != 0:
        return S
    for i in range(len(S)):
        if int(S[i]) %2 != 0:
            St += S[i]
    return St
def countProduct(n):

    product = 1
    temp = 0
    while n>0:
        temp = n % 10
        product = product * temp
        n = n//10
    return product
def ProArr(arr):
    for i in range(len(arr)):
        arr[i] = arr[i] ** 2
    return arr


S = [1,2,3,4,5]
print(ProArr(S))