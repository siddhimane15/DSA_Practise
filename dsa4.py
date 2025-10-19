def find_max_sum_subarray(arr):
    max_sum = float('-inf')
    current_sum = 0
    start = 0
    end = 0
    temp_start = 0

    for i in range(len(arr)):
        current_sum += arr[i]
        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i
        if current_sum < 0:
            current_sum = 0
            temp_start = i + 1

    print("Maximum Sum:", max_sum)
    print("Elements:", arr[start:end+1])

if __name__ == "__main__":
    arr = [1,2,3,4,5]
    find_max_sum_subarray(arr)