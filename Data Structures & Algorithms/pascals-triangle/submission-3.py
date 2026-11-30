class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ret = []
        if numRows == 1:
            return [[1]]
        if numRows == 2:
            return [[1],[1,1]]
        for i in range(numRows+1):
            row = [1] * i
            print(i)
            for j in range(1,i-1):
                row[j] = prev[j-1] + prev[j]
            prev = row[::]
            ret.append(prev[::])
        return ret[1:]