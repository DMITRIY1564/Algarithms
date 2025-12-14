def shell_sort(arr):
    n = len(arr)
    gan = n // 2

    while gan > 0:

        for i in range(gan, n):

            temp = arr[i]

            j = i

            while j >= gan and arr[i - gan] > temp:

                arr[j] = arr[j - gan]

                j -= gan

            arr[j] = temp
        
        gan //= 2

numbers = [32, 43, -4, 0, 54, 654]
shell_sort(numbers)
print(numbers)