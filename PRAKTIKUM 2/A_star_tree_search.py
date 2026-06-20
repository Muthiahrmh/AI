from queue import PriorityQueue 

# Fungsi untuk algoritma A* Tree Search 
def a_star_search(graph, start, goal, heuristic): 
    frontier = PriorityQueue()  # Antrian prioritas untuk menyimpan simpul yang akan dieksplorasi 
    frontier.put(start, 0)  # Menambahkan simpul awal ke dalam antrian dengan nilai prioritas 0 
    explored = set()  # Set untuk menyimpan simpul yang sudah dieksplorasi 
    
    while not frontier.empty(): 
        current_node = frontier.get()  # Mengambil simpul dengan nilai prioritas terendah dari antrian 

        if current_node == goal: 
            print("Simpul tujuan sudah ditemukan!") 
            return True  # Mengembalikan True jika simpul tujuan sudah ditemukan 

        explored.add(current_node)  # Menandai simpul saat ini sebagai sudah dieksplorasi 

        for neighbor in graph[current_node]: 
            if neighbor not in explored: 
                priority = heuristic[neighbor] + graph[current_node][neighbor]  # Menambahkan nilai heuristik dan biaya langkah 
                frontier.put(neighbor, priority)  # Menambahkan simpul tetangga ke dalam antrian dengan nilai prioritas A* 
        
    print("Simpul tujuan tidak ditemukan!") 
    return False  # Mengembalikan False jika simpul tujuan tidak ditemukan 

# Daftar heuristik untuk setiap simpul 
heuristic = { 
    'A': 9, 
    'B': 4, 
    'C': 2, 
    'D': 5, 
    'E': 3, 
    'S': 7, 
    'G': 0 
} 

# Graf (dalam bentuk daftar kejadian) 
graph = { 
    'S': {'A': 3, 'E': 2}, 
    'A': {'B': 3, 'C': 4}, 
    'B': {'D': 5}, 
    'C': {'G': 7}, 
    'D': {'G': 3}, 
    'E': {'D': 6} 
} 

# Titik awal dan tujuan 
start_node = 'S' 
goal_node = 'G' 

# Panggil fungsi a_star_search 
a_star_search(graph, start_node, goal_node, heuristic)