def liner_search(arr , target):
    for i in range (len(arr)):
        if arr[i] == target:
            return 1
    return -1

if __name__ == "__main__":
    arr = [5,87,90,19,21,23,67]
    target = 87
    result = liner_search(arr,target)
    if result != -1:
        print(f"the index is {result}")
    else:
        print("error not found what you want")