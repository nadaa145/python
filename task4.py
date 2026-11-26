def avg(nums):
    s = 0
    for n in nums:
        s = s + n
    return s / len(nums)

def big_small(nums):
    b = nums[0]
    sm = nums[0]
    for n in nums:
        if n > b:
            b = n
        if n < sm:
            sm = n
    return b, sm

def prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def evens(nums):
    res = []
    for n in nums:
        if n % 2 == 0:
            res.append(n)
    return res

def top(d):
    name = ""
    score = -1
    for k, v in d.items():
        if v > score:
            score = v
            name = k
    return name, score