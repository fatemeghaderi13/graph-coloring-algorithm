import networkx as nx
from networkx.algorithms import coloring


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


def parallel_coloring(graph):
    """
    Color a graph using NetworkX greedy coloring with 'largest_first' strategy.
    
    This algorithm uses the 'largest_first' heuristic which processes nodes
    in descending order of their degree (number of connections). This approach
    generally produces better results (fewer colors) than random ordering.
    
    Time Complexity: O(V log V + E)
    Space Complexity: O(V + E)
    
    Args:
        graph (list): List of tuples representing edges
    
    Returns:
        tuple: (num_colors, node_colors) where:
            - num_colors (int): Total number of colors used
            - node_colors (list): Color assignment for each node in sorted order
    """
    # Create NetworkX graph object
    G = nx.Graph()

    # Add all edges to the graph
    # Time Complexity: O(E)
    for edge in graph:
        G.add_edge(edge[0], edge[1])

    # Apply greedy coloring with 'largest_first' strategy
    # This processes nodes in descending order of degree
    # Time Complexity: O(V + E)
    color_dict = coloring.greedy_color(G, strategy="largest_first")

    # Extract results
    num_colors = len(set(color_dict.values()))
    node_colors = [color_dict[node] for node in sorted(color_dict.keys())]

    return num_colors, node_colors


# Main execution
if __name__ == "__main__":
    connections = read_input('input.txt')
    num_colors, node_colors = parallel_coloring(connections)
    save_output('output_parallel.txt', num_colors, node_colors)