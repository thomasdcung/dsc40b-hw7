def biggest_descendent(graph, root, value):
    
    result = {}

    def dfs_post_order(node):

        max_val = value[node]
        
        for neighbor in graph.neighbors(node):
            child_max = dfs_post_order(neighbor)
            if child_max > max_val:
                max_val = child_max
                
        result[node] = max_val
        return max_val

    dfs_post_order(root)
    return result