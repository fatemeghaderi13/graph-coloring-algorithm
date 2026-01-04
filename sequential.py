def read_input(file_path):
    """
    Read graph edges from input file.
    
    Args:
        file_path (str): Path to input file containing edges in format 'node1-node2'
    
    Returns:
        list: List of tuples representing edges
    """
    with open(file_path, 'r') as file:
        lines = file.readlines()
    connections = [tuple(map(int, line.strip().split('-'))) for line in lines]
    return connections


def save_output(file_path, num_colors, node_colors):
    """
    Save coloring result to output file.
    
    Args:
        file_path (str): Path to output file
        num_colors (int): Total number of colors used
        node_colors (list): List of colors assigned to each node
    """
    with open(file_path, 'w') as file:
        file.write(f"Number of color {num_colors}\n")
        file.write("Node color " + " ".join(map(str, node_colors)))


def sequential_coloring(graph):
    """
    Color a graph using sequential greedy algorithm.
    
    This algorithm processes nodes in sorted order and assigns each node
    the smallest available color that doesn't conflict with its neighbors.
    
    Time Complexity: O(V × E) worst case, O(V²) for dense graphs
    Space Complexity: O(V)
    
    Args:
        graph (list): List of tuples representing edges
    
    Returns:
        tuple: (num_colors, node_colors) where:
            - num_colors (int): Total number of colors used
            - node_colors (list): Color assignment for each node in sorted order
    """
    colors = {}
    
    def get_neighbors(node):
        """
        Get all neighbors of a given node.
        
        Time Complexity: O(E)
        """
        neighbors = []
        for edge in graph:
            if node in edge:
                # Get the other node from the edge
                neighbor = edge[1] if edge[0] == node else edge[0]
                neighbors.append(neighbor)
        return neighbors

    def get_available_color(node):
        """
        Find the smallest color not used by any neighbor.
        
        Starts from color 1 and returns the first color not in use.
        
        Time Complexity: O(degree of node)
        """
        # Get colors used by all colored neighbors
        neighbor_colors = set()
        for neighbor in get_neighbors(node):
            if neighbor in colors:
                neighbor_colors.add(colors[neighbor])
        
        # Find the smallest color not in use
        color = 1
        while color in neighbor_colors:
            color += 1
        return color

    # Get all unique nodes and sort them
    sorted_nodes = sorted(set(node for edge in graph for node in edge))

    # Assign colors to each node in order
    for node in sorted_nodes:
        colors[node] = get_available_color(node)

    # Prepare output
    num_colors = len(set(colors.values()))
    node_colors = [colors[node] for node in sorted_nodes]

    return num_colors, node_colors


# Main execution
if __name__ == "__main__":
    connections = read_input('input.txt')
    num_colors, node_colors = sequential_coloring(connections)
    save_output('output_sequential.txt', num_colors, node_colors)