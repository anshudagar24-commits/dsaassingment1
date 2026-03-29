
# Algorithmic Efficiency & Recursion Toolkit (AERT)

class StackADT:
    def __init__(self):
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        if not self.is_empty():
            return self.data.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.data[-1]
        return None

    def is_empty(self):
        return len(self.data) == 0

    def size(self):
        return len(self.data)


# -------- Factorial --------
def factorial(n):
    if n < 0:
        return "Invalid Input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


# -------- Fibonacci --------
naive_calls = 0
memo_calls = 0

def fib_naive(n):
    global naive_calls
    naive_calls += 1

    if n <= 1:
        return n
    return fib_naive(n-1) + fib_naive(n-2)


memo = {}
def fib_memo(n):
    global memo_calls
    memo_calls += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        memo[n] = n
        return n

    memo[n] = fib_memo(n-1) + fib_memo(n-2)
    return memo[n]


# -------- Tower of Hanoi --------
def hanoi(n, source, auxiliary, destination, stack=None):
    if n == 1:
        move = f"Move disk 1 from {source} to {destination}"
        print(move)
        if stack:
            stack.push(move)
        return

    hanoi(n-1, source, destination, auxiliary, stack)

    move = f"Move disk {n} from {source} to {destination}"
    print(move)
    if stack:
        stack.push(move)

    hanoi(n-1, auxiliary, source, destination, stack)


# -------- Binary Search --------
def binary_search(arr, key, low, high, stack=None):
    if low > high:
        return -1

    mid = (low + high) // 2

    if stack:
        stack.push(mid)

    if arr[mid] == key:
        return mid
    elif arr[mid] > key:
        return binary_search(arr, key, low, mid-1, stack)
    else:
        return binary_search(arr, key, mid+1, high, stack)


# -------- Main Test Runner --------
def main():
    print("----- FACTORIAL -----")
    for n in [0,1,5,10]:
        print(f"{n}! =", factorial(n))

    print("\n----- FIBONACCI -----")
    global naive_calls, memo_calls

    for n in [5,10,20,30]:
        naive_calls = 0
        memo_calls = 0
        memo.clear()

        print(f"n = {n}")
        print("Naive:", fib_naive(n), "Calls:", naive_calls)
        print("Memo:", fib_memo(n), "Calls:", memo_calls)
        print()

    print("----- TOWER OF HANOI (N=3) -----")
    stack = StackADT()
    hanoi(3, 'A', 'B', 'C', stack)

    print("\nStored Moves in Stack:", stack.size())

    print("\n----- BINARY SEARCH -----")
    arr = [1,3,5,7,9,11,13]

    for key in [7,1,13,2]:
        stack = StackADT()
        index = binary_search(arr, key, 0, len(arr)-1, stack)
        print("Key:", key, "Index:", index, "Mid visited:", stack.data)

    arr = []
    print("Empty array search:", binary_search(arr,5,0,len(arr)-1))


if __name__ == "__main__":
    main()
