class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        tupList = [] # (position, speed)
        stack, ret = [], 0
        for i in range(len(position)):
            tupList.append((position[i], speed[i]))

        tupList.sort(reverse=True)

        for i in range(len(tupList)):
            if stack:
                curTime = (target-tupList[i][0]) / tupList[i][1]
                prevTime = (target-stack[0][0]) / stack[0][1]
                if curTime <= prevTime:
                    stack.append(tupList[i])
                    continue
                else:
                    ret += 1
                    while stack:
                        stack.pop()
            stack.append(tupList[i])

        if stack:
            ret += 1
        return ret

