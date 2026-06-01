from collections import defaultdict, deque

def solve_erdos_numbers():
    print("=== Erdős Number Calculator (Graph BFS) ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    while True:
        # 1. Build the Collaboration Graph
        print("Enter co-author pairs (e.g., 'Erdos Alice').")
        print("Type 'DONE' when you are finished adding edges.")
        
        graph = defaultdict(list)
        authors_seen = set()
        
        while True:
            user_input = input("  Pair: ").strip()
            
            if user_input.upper() == 'DONE':
                break
            if user_input.lower() in ['exit', 'quit']:
                print("Exiting calculator. Goodbye!")
                return
                
            parts = user_input.split()
            if len(parts) != 2:
                print("  -> Error: Please enter exactly two names separated by a space.")
                continue
                
            # Add undirected edges between the two authors
            a, b = parts[0], parts[1]
            graph[a].append(b)
            graph[b].append(a)
            
            # Keep track of all unique authors we've seen
            authors_seen.add(a)
            authors_seen.add(b)

        if not graph:
            print("\n  -> No collaborations were entered. Let's start over.\n")
            continue

        # 2. BFS Setup
        erdos_numbers = {}
        queue = deque()
        source = "Erdos"
        
        # 3. BFS Execution (if Erdos is actually in the network)
        if source in authors_seen:
            queue.append(source)
            erdos_numbers[source] = 0
            
            while queue:
                current = queue.popleft()
                
                # Check all co-authors of the current author
                for neighbor in graph[current]:
                    # If they don't have an Erdos number yet, give them one
                    if neighbor not in erdos_numbers:
                        erdos_numbers[neighbor] = erdos_numbers[current] + 1
                        queue.append(neighbor)
        
        # 4. Print Results
        print("\n  -> 🏆 ERDŐS NUMBERS:")
        # Sort alphabetically for a clean output
        for author in sorted(authors_seen):
            if author in erdos_numbers:
                print(f"     {author} -> {erdos_numbers[author]}")
            else:
                print(f"     {author} -> Infinity (No connection to Erdos)")
                
        print("\n" + "="*45 + "\n")

if __name__ == "__main__":
    solve_erdos_numbers()