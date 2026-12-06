class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        currFleetIndex = 0
        ans = 0
        posnspd = [(position[i],speed[i]) for i in range(len(position))]
        sortedPosNSpd = sorted(posnspd,reverse=True)
        for i in range(1,len(position)):
            currFleetTOA = self.toa(target,sortedPosNSpd[currFleetIndex])
            carTOA = self.toa(target,sortedPosNSpd[i])
            if carTOA > currFleetTOA:
                ans += 1
                currFleetIndex = i
        return ans + 1

        

    def toa(self,target: int, car: tuple[int]) -> int:
        return (target - car[0])/car[1]