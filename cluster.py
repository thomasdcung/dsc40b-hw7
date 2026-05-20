def cluster(graph, weights, level):

    visited = set()
    clusters = []

    for vertex in graph.vertices():
        if vertex not in visited:

            current_cluster = set()
            queue = [vertex]
            visited.add(vertex)
            
            while queue:
                curr = queue.pop(0)
                current_cluster.add(curr)
                
                for neighbor in graph.neighbors(curr):
                    if neighbor not in visited:
                        if weights(curr, neighbor) >= level:
                            visited.add(neighbor)
                            queue.append(neighbor)
            
            clusters.append(frozenset(current_cluster))

    return frozenset(clusters)