class Solution(object):
    def minimumCost(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """

        total = sum(cost)
        if len(cost) <= 2:
            return total
        else:
            cost.sort(reverse = True)
            price = 0
            i = 2
            while i < len(cost):
                price += cost[i]
                i += 3
        
            return total - price
