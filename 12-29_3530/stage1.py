class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0]*n


        # edge loop
        for u,v in edges:
            # pre[v] = 1 << u
            pre[v] |= 1 << u
        
        nodes = [(1<<v,pre[v],score[v]) for v in range(n)]
        f = [-1] * (1 << n)

        # dp initial condition
        f[0] = 0
        
        # f loop
        for s, profit in enumerate(f):
            if profit == -1:
                # this S is unreachable
                continue
            
            # position of v in the current topological order
            pos = s.bit_count() + 1

            # loop through each possible value of v
            for bit, need, val in nodes:
                if s & bit:
                    # v is already in s
                    continue
                if s & need != need:
                    # pre[v] is not a subset of S
                    # so not a topological order
                    continue

                # fix S+v
                t = s | bit

                # now dp to find f(S+v)
                f[t] = max(f[t], profit+pos*val)
            
        # f[-1] is f[full set]
        return f[-1]
                

