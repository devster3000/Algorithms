import sys

arr = [2, 6, 9, 3, 5, 1]


def bubbleSort(arr):
    n = len(arr)
    while True:
        swapped = False
        for i in range (n-1):
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                swapped = True
                print("Step: ", arr)
        if not swapped:
            break

    print(arr)


def mergeSort(arr):

    if len(arr) <= 1:
        return arr

    middle = len(arr) // 2
    left = mergeSort(arr[:middle])
    right = mergeSort(arr[middle:])
    finalarr = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            finalarr.append(left[i])
            i+= 1
        else:
            finalarr.append(right[j])
            j+= 1

    finalarr.extend(left[i:])
    finalarr.extend(right[j:])

    return finalarr

def insertionSort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
        print("Step:", arr)
    print(arr)


def main():
    choice = input("\n\nSort array picker:\n1. Bubble sort\n2. Merge sort\n3. Insertion sort\n4. Quit\n>>>")

    while True:
        match choice:
            case "1":
                print("\n==BUBBLE SORT==")
                bubbleSort(arr)
                main()
            case "2":
                print("\n\n ==MERGE SORT==")
                sortedarr = mergeSort(arr)
                print(sortedarr)
                main()
            case "3":
                print("\n\n==INSERTION SORT==")
                insertionSort(arr)
                main()
            case "4":
                sys.exit()

main()