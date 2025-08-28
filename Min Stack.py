def MinStack():
    T = int(input())  
    for _ in range(T):
        Q = int(input())   
        stack = []
        minStack = []

        for _ in range(Q):
            op = input().split()

            if op[0] == '3':  
                ele = int(op[1])
                stack.append(ele)
                if not minStack or ele <= minStack[-1]:
                    minStack.append(ele)

            elif op[0] == '4':
                if stack:
                    val = stack.pop()
                    if minStack and val == minStack[-1]:
                        minStack.pop()

            elif op[0] == '1': 
                if stack:
                    print(stack[-1])
                else:
                    print(-1)

            elif op[0] == '2': 
                if minStack:
                    print(minStack[-1])
                else:
                    print(-1)
MinStack()