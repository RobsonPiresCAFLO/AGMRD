import random
### ======================================================================= ######

# Cruzamento Parametrizado... 
# Entrada: 1 pai Elite, 1 Mãe da População --> Saida: 2 filhos

def PUC(Ie, Ip, HoE, display=0):   
    filho1 = []
    filho2 = []
    if display: print("\n>>>>> Realizando cruzamento parametrizado (PUC) e gerando indivíduo filho (Elite + Pop):")    
    
    for k, chave in enumerate(Ie): 
        prob = random.random()   
        if display: print(f"Pos:{k} - Valor: {chave}: ",end='')
        if (HoE > prob):
            if display: print(f"Cromossomo {chave} Elite")
            filho1.append(Ie[chave])
            filho2.append(Ip[chave])
        else:
            if display: print(f"Cromossomo {chave} de P")
            filho1.append(Ip[chave])
            filho2.append(Ie[chave])    
    
    print("PUC Finalizado")
    return filho1, filho2
    # Ic - Indivíuo cruzado

### ======================================================================= ######

def pmx_crossover(parent1, parent2):
    size = len(parent1)
    cxpoint1 = random.randint(0, size - 1)
    cxpoint2 = random.randint(cxpoint1 + 1, size)

    # Copy the selected part from the first parent to the offspring
    offspring1 = [None] * size
    offspring2 = [None] * size
    offspring1[cxpoint1:cxpoint2] = parent1[cxpoint1:cxpoint2]
    offspring2[cxpoint1:cxpoint2] = parent2[cxpoint1:cxpoint2]

    # Create mapping between the two parents
    mapping1 = {parent2[i]: parent1[i] for i in range(cxpoint1, cxpoint2)}
    mapping2 = {parent1[i]: parent2[i] for i in range(cxpoint1, cxpoint2)}

    # Handle the remaining elements by looking in the mapping
    for i in range(size):
        if offspring1[i] is None:
            current = parent2[i]
            while current in mapping1:
                current = mapping1[current]
            offspring1[i] = current

        if offspring2[i] is None:
            current = parent1[i]
            while current in mapping2:
                current = mapping2[current]
            offspring2[i] = current

    return offspring1, offspring2

### ======================================================================= ######

def cx_crossover(parent1, parent2):
    size = len(parent1)
    cycle_start = random.randint(0, size - 1)
    
    # Initialize offspring with elements from the first parent
    offspring1 = parent1.copy()
    offspring2 = parent2.copy()

    # Create a cycle
    cycle = [False] * size
    cycle_index = cycle_start

    while not cycle[cycle_index]:
        cycle[cycle_index] = True
        offspring1[cycle_index], offspring2[cycle_index] = parent2[cycle_index], parent1[cycle_index]
        index_in_parent2 = parent2.index(parent1[cycle_index])
        cycle_index = index_in_parent2

    return offspring1, offspring2
### ======================================================================= ######

def ox_crossover(parent1, parent2):
    size = len(parent1)
    cxpoint1 = random.randint(0, size - 1)
    cxpoint2 = random.randint(cxpoint1 + 1, size)

    # Initialize offspring with elements from the first parent
    offspring1 = parent1.copy()
    offspring2 = parent2.copy()

    # Extract the crossover segment from each parent
    segment1 = parent1[cxpoint1:cxpoint2]
    segment2 = parent2[cxpoint1:cxpoint2]

    # Remove elements in the crossover segment from the offspring
    offspring1 = [x for x in offspring1 if x not in segment2]
    offspring2 = [x for x in offspring2 if x not in segment1]

    # Insert the crossover segment into the offspring
    offspring1[cxpoint1:cxpoint1 + len(segment1)] = segment1
    offspring2[cxpoint1:cxpoint1 + len(segment2)] = segment2

    return offspring1, offspring2

### ======================================================================= ######
def ox2_crossover(parent1, parent2):
    size = len(parent1)
    cxpoint1 = random.randint(0, size - 1)
    cxpoint2 = random.randint(cxpoint1 + 1, size)

    # Initialize offspring with elements from the first parent
    offspring1 = parent1.copy()
    offspring2 = parent2.copy()

    # Extract the crossover segment from each parent
    segment1 = parent1[cxpoint1:cxpoint2]
    segment2 = parent2[cxpoint1:cxpoint2]

    # Remove elements in the crossover segment from the offspring
    offspring1 = [x for x in offspring1 if x not in segment2]
    offspring2 = [x for x in offspring2 if x not in segment1]

    # Insert the crossover segment into the offspring in reverse order
    offspring1[cxpoint1:cxpoint1 + len(segment1)] = segment2[::-1]
    offspring2[cxpoint1:cxpoint1 + len(segment2)] = segment1[::-1]

    return offspring1, offspring2

### ======================================================================= ######

def pos_crossover(parent1, parent2):
    size = len(parent1)

    # Choose two distinct positions in the parents
    pos1, pos2 = random.sample(range(size), 2)
    pos1, pos2 = min(pos1, pos2), max(pos1, pos2)

    # Initialize offspring with elements from the first parent
    offspring1 = parent1.copy()
    offspring2 = parent2.copy()

    # Extract the crossover segment from each parent
    segment1 = parent1[pos1:pos2+1]
    segment2 = parent2[pos1:pos2+1]

    # Replace the crossover segment in each offspring
    offspring1[pos1:pos2+1] = segment2
    offspring2[pos1:pos2+1] = segment1

    return offspring1, offspring2

### ======================================================================= ######

def edge_recombination_crossover(parent1, parent2):
    size = len(parent1)

    # Create a dictionary to represent the adjacency list
    adjacency_list = {node: set() for node in range(size)}

    # Populate the adjacency list based on the parents
    for p1, p2 in zip(parent1, parent2):
        adjacency_list[p1].add(p2)
        adjacency_list[p2].add(p1)

    # Select a starting node with neighbors
    current_node = random.choice([node for node, neighbors in adjacency_list.items() if neighbors])

    # Initialize offspring with the starting node
    offspring = [current_node]

    # Continue adding nodes to the offspring
    while len(offspring) < size:
        # Remove the current node from neighbors
        for node in adjacency_list:
            if current_node in adjacency_list[node]:
                adjacency_list[node].remove(current_node)

        # Select the next node based on neighbors
        neighbors = adjacency_list[current_node]
        if neighbors:
            current_node = min(neighbors, key=lambda x: len(adjacency_list[x]))
        else:
            break  # If no neighbors, exit the loop

        # Add the selected node to the offspring
        offspring.append(current_node)

    # Randomly split the offspring into two children
    split_point = random.randint(1, size - 1)
    child1 = offspring[:split_point]
    child2 = offspring[split_point:]

    return child1, child2

### ======================================================================= ######

def eax_crossover(parent1, parent2, distance_matrix):
    size = len(parent1)

    # Create an edge set for each parent
    edges1 = set(zip(parent1, parent1[1:] + [parent1[0]]))
    edges2 = set(zip(parent2, parent2[1:] + [parent2[0]]))

    # Initialize the offspring with a copy of one parent
    offspring = parent1.copy()

    # Determine the common edges between parents
    common_edges = edges1.intersection(edges2)

    while common_edges:
        # Choose a random common edge
        common_edge = random.choice(list(common_edges))

        # Find the corresponding nodes in the parents
        node1_1, node1_2 = common_edge
        node2_1, node2_2 = common_edge if node1_1 in parent2 else (node1_2, node1_1)

        # Determine the successors of the nodes
        succ1_1, succ1_2 = parent1[(parent1.index(node1_1) + 1) % size], parent1[(parent1.index(node1_2) + 1) % size]
        succ2_1, succ2_2 = parent2[(parent2.index(node2_1) + 1) % size], parent2[(parent2.index(node2_2) + 1) % size]

        # Check the costs of adding/removing the edges
        cost_add = distance_matrix[node1_1][node2_2] + distance_matrix[node1_2][node2_1] - distance_matrix[node1_1][node1_2] - distance_matrix[node2_1][node2_2]
        cost_remove = distance_matrix[node1_1][succ1_1] + distance_matrix[node1_2][succ1_2] + distance_matrix[node2_1][succ2_1] + distance_matrix[node2_2][succ2_2] - distance_matrix[succ1_1][succ1_2] - distance_matrix[succ2_1][succ2_2]

        # Decide whether to add or remove the edge
        if cost_add < cost_remove:
            offspring[parent1.index(node1_1)] = node2_2
            offspring[parent1.index(node1_2)] = node2_1
        else:
            edges1.remove(common_edge)
            edges2.remove(common_edge)

        # Update the common edges
        common_edges = edges1.intersection(edges2)

    return offspring


