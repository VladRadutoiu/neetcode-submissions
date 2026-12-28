class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        visited = {}
        hand.sort()
        print(hand)

        while len(visited.keys()) < len(hand):
            start = None
            group = []
            for i in range(len(hand)):
                if len(group) == groupSize:
                    break
                if i not in visited:
                    if start == None:
                        start = hand[i]
                        visited[i] = True
                        group.append(hand[i])
                    else:
                        end = hand[i]
                        if end - start == 1:
                            visited[i] = True
                            group.append(hand[i])
                            start = end
            print(group)
            if len(group) != groupSize:
                return False

        return True