nums = list(map(int,list(input())))

ops = ["+++","++-","+-+","+--","-++","-+-","--+","---"]

for op in ops:
    o = list(op)
    start = nums[0]
    for i in range(3):
        if o[i] == "+":
            start += nums[i+1]
        else:
            start -= nums[i+1]
    if start == 7:
        ans = [str(nums[0])]
        for i in range(3):
            ans.append(o[i])
            ans.append(str(nums[i+1]))
        ans.append("=7")
        print("".join(ans))
        exit()