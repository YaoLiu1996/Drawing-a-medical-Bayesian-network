import bnlearn as bn
import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt


data_path = 'Your data path'
# Set matplotlib to support Chinese display
plt.rcParams['font.sans-serif'] = ['SimHei']  # Specify default font, SimHei is bold
plt.rcParams['axes.unicode_minus'] = False  # Fix the issue where minus sign '-' displays as square when saving images


def discretize_column_values(data, bins):
    """Custom discretization function using custom bin boundaries"""
    bins_sorted = sorted(bins)
    bins_with_inf = [-np.inf] + bins_sorted + [np.inf]
    labels = list(range(len(bins_with_inf) - 1))
    discretized = pd.cut(data, bins=bins_with_inf, labels=labels, include_lowest=True)
    return discretized.astype(int)


# Define worksheet configuration
sheets_info = [
    {
        "sheet_name": "Your sheet name",
        "variable_name": 'Your variable name',
        "special_columns": {
            # Example: Column 13 (index 12) uses discretization with bins [50, 75]
            # 12: {"bins": [50, 75]},
            # Example: Column 14 (index 13) uses discretization with bins [1.5, 3.0]
            # 13: {"bins": [1.5, 3.0]}
        }
    }
]


# Markov blanket extraction function
def get_markov_blanket_details(G, node):
    parents = list(G.predecessors(node))
    children = list(G.successors(node))
    spouses = []
    for child in children:
        spouses += [p for p in G.predecessors(child) if p != node]
    spouses = list(set(spouses))
    markov_blanket = list(set(parents + children + spouses))
    return parents, children, spouses, markov_blanket


# Process all worksheets
all_results = ""
for sheet_info in sheets_info:
    # Read configuration
    sheet_name = sheet_info["sheet_name"]
    target_var = sheet_info["variable_name"]
    special_cols = sheet_info.get("special_columns", {})

    # Read data
    try:
        data = pd.read_excel(data_path, sheet_name=sheet_name)
    except Exception as e:
        print(f"Error reading {sheet_name}: {str(e)}")
        continue

    # Data preprocessing
    processed_data = data.copy()

    # Process special columns
    for col_idx, config in special_cols.items():
        try:
            col_name = data.columns[col_idx]
            bins = config.get("bins", None)

            processed_data[col_name] = discretize_column_values(data[col_name], bins)
            
        except IndexError:
            print(f"Worksheet {sheet_name} does not have column {col_idx + 1}")
        except Exception as e:
            print(f"Error processing column {col_idx + 1}: {str(e)}")
            continue

    # Bayesian network learning
    try:
        model = bn.structure_learning.fit(processed_data, methodtype='hc', scoretype='bic')
        G = model['model']
        parents, children, spouses, mb = get_markov_blanket_details(G, target_var)
    except Exception as e:
        print(f"Modeling failed: {str(e)}")
        continue

    # Summarize results
    results = f"\nSheet: {sheet_name}, Variable: {target_var}\n"
    results += f"Parent nodes: {parents}\n"
    results += f"Child nodes: {children}\n"
    results += f"Spouse nodes (other parents of children): {spouses}\n"
    results += f"Markov blanket nodes: {mb}\n\n"

    # Add to all results string
    all_results += results
    print(all_results)

    # Convert bnlearn DAG to networkx DiGraph
    G_nx = nx.DiGraph()
    for edge in G.edges():
        G_nx.add_edge(edge[0], edge[1])



     # ========== Draw Bayesian network for all variables ==========
    # Define node styles
    default_color = 'white'  # Node fill color (white background)
    special_color = 'lightblue'  # Target node color
    edge_color = 'black'  # Border color (black circle)
    font_color = 'black'  # Text color
    line_width = 1.2  # Border thickness
    node_size = 2000  # Uniform node size
    font_size = 8  # Font size
    arrowsize = 15  # Arrow size

    # Generate style list
    node_colors = [special_color if node == target_var else default_color for node in G_nx.nodes]
    edge_colors = [edge_color] * len(G_nx.nodes)  # All node border colors

    # Draw DAG
    pos = nx.circular_layout(G_nx)
    plt.figure(figsize=(10, 8))

    nx.draw(G_nx, pos,
            with_labels=True,
            node_color=node_colors,  
            edgecolors=edge_color,  
            linewidths=line_width,  
            node_size=node_size,
            font_size=font_size,
            font_weight='bold',
            arrowsize=arrowsize,
            edge_color='black',  
            font_color=font_color)  

    plt.title(f"Bayesian Network DAG - {sheet_name} (Variable: {target_var})", fontsize=12)
    plt.show()

    # ========== Draw local network of target variable and its Markov blanket ==========
    # Generate subgraph containing target variable and Markov blanket nodes
    subgraph_nodes = set(mb)
    subgraph_nodes.add(target_var)  # Ensure target variable is included
    subgraph_nodes = list(subgraph_nodes)

    # Create subgraph (including all related edges)
    subgraph = G_nx.subgraph(subgraph_nodes)

    # Set subgraph visualization parameters
    pos_sub = nx.circular_layout(subgraph)  #, k=0.5, iterations=50)  # Adjust spring layout parameters
    plt.figure(figsize=(10, 8))
    node_colors_sub = [special_color if node == target_var else default_color for node in subgraph.nodes]

    # Draw subgraph
    nx.draw(subgraph,
            pos_sub,
            with_labels=True,
            node_color=node_colors_sub,
            edgecolors=edge_color,
            node_size=node_size,
            font_size=8,
            font_weight='bold',
            arrowsize=15,
            edge_color='black',
            width=1.0)  # Increase edge width

    # Highlight Markov blanket relationships
    plt.title(f"Markov Blanket Local Network - {target_var} ({sheet_name})",
              fontsize=14,
              pad=20)  # Increase title spacing
    plt.show()