def Positivity():
    n = int(input())
    arr = list(map(int, input().split()))
    neg=0
    pos =0
    for i in range(n):
        if arr[i] > 0:
            pos+=1
        else:
            neg+=1
    if pos > neg:
        print("Positivity")
    elif neg > pos:
        print("Negativity")
    else:
        print("Negativity")

Positivity()