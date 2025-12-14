
def bubble_sot(arr):

    n = len(arr)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


numbers = [4, 0, 32, 43, 5, -1, -5]
bubble_sot(numbers)
print(numbers) # Получаем [-5, -1, 0, 4, 5, 32, 43] 