class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        driving = [pos for pos in position if pos < target]
        fleet = [0 for i in range(len(position))]
        visitedPos = {}

        positionC = [[position[i], speed[i]] for i in range(len(position))]
        positionC.sort(reverse=True)

        time = [0 for i in range(len(position))]

        for i in range(len(position)):
            position[i] = positionC[i][0]
            speed[i] = positionC[i][1]

        # while len(driving) > 0:
        #     print(position)
        #     for i in range(len(position)):
        #         position[i] += speed[i]
        #         if position[i] > target:
        #             continue
        #         if i > 0 and fleet[i] == 0:
        #             if position[i] > position[i -1]:
        #                 position[i] = position[i -1]
        #                 speed[i] = speed[i - 1]
        #             elif position[i] == position[i -1]:
        #                 position[i] = position[i -1]
        #                 speed[i] = speed[i - 1]
        #                 fleet[i] = 1
        #     driving = [pos for pos in position if pos < target]
        
        # return len([f for f in fleet if f == 0])


        for i in range(len(position)):
            remaining = target - position[i]
            t = remaining / speed[i]
            r = remaining % speed[i]
            time[i] = t

        print(time)
        for i in range(1, len(position)):
            if time[i] <= time[i - 1]:
                fleet[i] = 1
                time[i] = time[i - 1]

        return len([f for f in fleet if f == 0]) 
