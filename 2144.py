class Solution(object):
    def minimumCost(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """

        cost.sort(reverse = True)
        total = sum(cost)
        price = 0
        i = 2
        while i < len(cost):
            price += cost[i]
            i += 3
        
        return total - price
