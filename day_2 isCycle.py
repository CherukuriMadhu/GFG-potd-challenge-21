class Solution:
	def isCycle(self, adj: list) -> bool:

		n = len(adj)
		dp = [False]*n
		
		def dfs(u, v):
		    dp[u] = True
		    for i in adj[u]:
		        if not dp[i]:
		            if dfs(i, u):
		                return True
		        elif i != v:
		              return True
		    return False
		      
	    for i in range(n):
	        if not dp[i]:
	            if dfs(i,-1):
	                return True
	    return False
		        