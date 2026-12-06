class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        in_deg = defaultdict(int)
        out_deg = defaultdict(int)


        for u , v in pairs:
            adj[u].append(v)
            in_deg[v] += 1
            out_deg[u] += 1


        start = pairs[0][0]
        for u in out_deg:
            if out_deg[u] - in_deg[u] == 1:
                start = u
                break
        
        stack =[start]
        path_nodes = []

        while stack:
            u = stack[-1]

            if adj[u]:
                v = adj[u].pop()
                stack.append(v)
            else:
                path_nodes.append(stack.pop())
        
        path_nodes.reverse()
    
        return[
            [path_nodes[i] , path_nodes[i+1]] for i in range(len(path_nodes) -1 )
        ]