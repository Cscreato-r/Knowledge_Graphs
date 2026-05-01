import networkx as nx

# Create a Knowledge Graph
kg = nx.DiGraph()

# Add nodes (entities)
kg.add_node("Goa", type="Place")
kg.add_node("Seafood", type="Food")
kg.add_node("Beach", type="Category")
kg.add_node("Wine", type="Drink")

# Add relationships (edges)
kg.add_edge("Goa", "Beach", relation="has_type")
kg.add_edge("Goa", "Seafood", relation="offers")
kg.add_edge("Seafood", "Wine", relation="pairs_with")

# Function to display graph relations
def display_kg(graph):
    print("Knowledge Graph Relations:")
    for u, v, data in graph.edges(data=True):
        print(f"{u} --({data['relation']})--> {v}")

# Query function
def query_place(place):
    print(f"\nDetails for {place}:")
    for neighbor in kg[place]:
        relation = kg[place][neighbor]['relation']
        print(f"{place} {relation} {neighbor}")

# Run
display_kg(kg)
query_place("Goa")
