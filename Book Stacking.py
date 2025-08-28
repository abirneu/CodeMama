def BookStacking():
    n = int(input())
    stack = []
    for _ in range(n):
        x_r = input().split()
        x = int(x_r[0])
        if x == 1:
            if len(x_r) > 1:
                r = int(x_r[1])
                stack.append(r)
            
        elif x == 2:
            if stack:
                print(stack.pop())
            else:
                print(-1)

BookStacking()