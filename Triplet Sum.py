def TripletSum():
    n = int(input())
    arr = list(map(int, input().split()))
    p = int(input())

    arr.sort()

    for i in range(n - 2):
        left = i + 1
        right = n - 1

        while left < right:
            total = arr[i] + arr[left] + arr[right]

            if total == p:
                print(arr[i], arr[left], arr[right])
                return  
            elif total < p:
                left += 1
            else:
                right -= 1

TripletSum()