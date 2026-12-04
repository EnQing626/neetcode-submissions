class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res=[]
        intervals.sort(key=lambda x:x[0])#Important
        res.append(intervals[0])
        for i in range(1,len(intervals)):
            pre_end=res[-1][1]
            if pre_end>=intervals[i][0]:
                res[-1][1]=max(pre_end,intervals[i][1])
            else:
                res.append(intervals[i])
        return res
        