def find_max_sum_subarray(arr):
    max_sum=int()
    current_sum=0
    start=0
    end=0
    temp_start=0
    for i in range(len(arr)):
        current_sum+=arr[i]
    if current_sum > max_sum:
      max_sum=current_sum
      start=temp_start
      end=i
    if current_sum<0:
      current_sum=0
      temp_start=i+1
print("maximum sum.{max_sum}")
print("elements:",end="")
for i in range(start,end+1):
      print(arr[i],end="")


if __name__=="__main__"     :
      arr=[1,3,-2,5] 
      find_max_sum_subarray(arr)      




