class Solution(object):
    def minimumCost(self, cost1, cost2, costBoth, need1, need2):
        c = min(need1, need2)

        o1 = need1 * cost1 + need2 * cost2

        o2 = (c * costBoth +
                   (need1-c) * cost1 +
                   (need2-c) * cost2)

        o3 = max(need1, need2) * costBoth

        return min(o1, o2, o3)

        