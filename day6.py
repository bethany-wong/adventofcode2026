from collections import deque
import numpy as np

def bfs(connections, start):
    queue = deque()
    distance = [0 for i in range(max(connections.keys())+1)]
    queue.append(start)
    distance[start] = 0
    while queue:
        current = queue.popleft()
        for next in connections[current]:
            if distance[next] == 0 and next != start:
                distance[next] = distance[current] + 1
                queue.append(next)
    return distance

def bfs_with_coord(connections, start):
    queue = deque()
    coordinates = [[] for i in range(max(connections.keys()) + 1)]
    last_id = [-1 for i in range(max(connections.keys()) + 1)]

    coordinates[start] = [0,0]
    pair1 = [connections[start][0]]
    pair2 = []
    for i in range(1,4):
        if len(set(connections[connections[start][0]]) & set(connections[connections[start][i]])) == 1:
            pair1.append(connections[start][i])
        else:
            pair2.append(connections[start][i])

    coordinates[pair1[0]], coordinates[pair1[1]], coordinates[pair2[0]], coordinates[pair2[1]] = [0, 1], [0, -1], [-1, 0], [1, 0]
    for id in pair1 + pair2:
        last_id[id] = start
        queue.append(id)

    while queue:
        current = queue.popleft()
        last_node = last_id[current]
        neighbors_of_last_id = connections[last_node]
        for next in connections[current]:
            if not coordinates[next] and next != start:
                vector = [coordinates[current][0] + coordinates[current][0] - coordinates[last_node][0], coordinates[current][1] + coordinates[current][1] - coordinates[last_node][1]]
                for neighbor in neighbors_of_last_id:
                    if neighbor == current:
                        continue
                    if next in connections[neighbor]:
                        vector = [coordinates[current][0] + coordinates[neighbor][0] - coordinates[last_node][0], coordinates[current][1] + coordinates[neighbor][1] - coordinates[last_node][1]]
                coordinates[next] = vector
                last_id[next] = current
                queue.append(next)
    return coordinates


def main(input):
    connections = {}
    for line in input.splitlines():
        ids = line.split("-")
        connections[int(ids[0])] = connections.get(int(ids[0]), []) + [int(i) for i in ids[1].split(",")]
        for id in ids[1].split(","):
            connections[int(id)] = connections.get(int(id), []) + [int(ids[0])]

    corners = []
    for id in connections:
        if len(connections[id]) == 2:
            corners.append(id)

    diag_connections = {}
    for id in connections:
        c = []
        for other in connections:
            if id == other:
                continue
            if len(set(connections[id]) & set(connections[other])) == 2:
                c.append(other)
        diag_connections[id] = c

    distance_matrix = [[-1 for i in range(max(connections.keys())+1)] for j in range(max(connections.keys())+1)]
    middle = 0
    for a in diag_connections.keys():
        distance_matrix[a] = bfs(diag_connections, a)
        dist2corner = -1
        equidistance = True
        for corner in corners:
            if dist2corner == -1:
                dist2corner = distance_matrix[a][corner]
            elif dist2corner != distance_matrix[a][corner]:
                equidistance = False
        if equidistance and dist2corner != 0:
            middle = a
            break

    print(f"Part 1: {middle}")

    coordinates = bfs_with_coord(connections, middle)
    A = np.column_stack((np.array([coordinates[1], coordinates[2], coordinates[3]]), np.ones(3)))
    B = np.array([[47,30], [29,59],[56,35]])
    M = np.linalg.solve(A, B)
    print(f"Part 2: {np.array(coordinates[2026] + [1])@M}")

with open('inputs/day6', 'r') as file:
    main(file.read())