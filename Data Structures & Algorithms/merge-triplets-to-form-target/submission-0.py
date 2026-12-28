class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        
        targetArrays = [[],[],[]]

        for i, triplet in enumerate(triplets):
            if triplet[0] == target[0]:
                targetArrays[0].append(i)
            if triplet[1] == target[1]:
                targetArrays[1].append(i)
            if triplet[2] == target[2]:
                targetArrays[2].append(i)

        if len(targetArrays[0]) == 0 or len(targetArrays[1]) == 0 or len(targetArrays[2]) == 0:
            return False

        for i0 in targetArrays[0]:
            for i1 in targetArrays[1]:
                for i2 in targetArrays[2]:
                    if [max(triplets[i0][0], triplets[i1][0], triplets[i2][0]), max(triplets[i0][1], triplets[i1][1], triplets[i2][1]), max(triplets[i0][2], triplets[i1][2], triplets[i2][2])] == target:
                        return True

        return False