class solution:
    def twosum(self,nums,target):
        seen={}
        for i,num in enumerate(nums):
            needed=target-num
            if needed in seen:
                return[seen[needed],i]
            seen[num]=i

obj=solution()
print(obj.twosum([2,7,11,15],19))     
print(obj.twosum([2,7,11,15],9)) 
print(obj.twosum([2,7,11,15],13))           