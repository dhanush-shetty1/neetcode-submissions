class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj=[[] for _ in range(n)]
        visited=[0]*n
        ans=0

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        q=deque() 
        def bfs(node):
            q.append(node)
            visited[node]=1
            
            while q:
                u=q.popleft()
                visited[u]=1

                for neighbor in adj[u]:
                    if visited[neighbor]==0:
                        q.append(neighbor)
                        visited[neighbor]=1
        
        for i in range(len(adj)):
            if visited[i]==0:
                ans+=1
                bfs(i)
        
        return ans





        