from queue import Queue, PriorityQueue

start_state = (3, 3, 1)
goal_state = (0, 0, 0)


# Generating all possible moves from the current state. Return a list with only the valid states.
def valid_moves(state):
    missionaries, cannibals, boat = state
    moves = []

    if boat == 1:
        if missionaries >= 1:
            moves.append((missionaries - 1, cannibals, 0))
        if cannibals >= 1:
            moves.append((missionaries, cannibals - 1, 0))
        if missionaries >= 2:
            moves.append((missionaries - 2, cannibals, 0))
        if cannibals >= 2:
            moves.append((missionaries, cannibals - 2, 0))
        if missionaries >= 1 and cannibals >= 1:
            moves.append((missionaries - 1, cannibals - 1, 0))
    else:
        if 3 - missionaries >= 1:
            moves.append((missionaries + 1, cannibals, 1))
        if 3 - cannibals >= 1:
            moves.append((missionaries, cannibals + 1, 1))
        if 3 - missionaries >= 2:
            moves.append((missionaries + 2, cannibals, 1))
        if 3 - cannibals >= 2:
            moves.append((missionaries, cannibals + 2, 1))
        if 3 - missionaries >= 1 and 3 - cannibals >= 1:
            moves.append((missionaries + 1, cannibals + 1, 1))

    # List of valid states. Loop through moves and add only the valid moves to valid_states.
    valid_states = []
    for move in moves:
        if is_valid_state(move):
            valid_states.append(move)

    return valid_states


def is_valid_state(state):
    missionaries, cannibals, _ = state

    if missionaries < 0 or missionaries > 3 or 3 - missionaries < 0 or 3 - missionaries > 3:
        return False

    if cannibals < 0 or cannibals > 3 or 3 - cannibals < 0 or 3 - cannibals > 3:
        return False

    if (0 < missionaries < cannibals) or (0 < 3 - missionaries < 3 - cannibals):
        return False

    return True


def is_goal_state(state):
    return state == goal_state


def heuristic(state):
    # Extract the missionaries, cannibals, and boat location from the state.
    missionaries, cannibals, boat = state

    # Calculate the remaining missionaries and cannibals based on the boat's location.
    if boat == 0:
        remaining_missionaries = missionaries
        remaining_cannibals = cannibals
    else:
        remaining_missionaries = 3 - missionaries
        remaining_cannibals = 3 - cannibals

    # Return the estimated cost as the heuristic value.
    return max(remaining_missionaries, remaining_cannibals) / 2



def bfs(start_state, is_goal_state, get_valid_moves):
    queue = Queue()
    visited = set()
    queue.put((start_state, [start_state]))
    nodes_explored = 0

    while not queue.empty():
        state, path = queue.get()

        if state in visited:
            continue

        visited.add(state)
        nodes_explored += 1

        if is_goal_state(state):
            return nodes_explored, path

        next_states = get_valid_moves(state)

        for next_state in next_states:
            next_path = path + [next_state]
            queue.put((next_state, next_path))

    return nodes_explored, None


def iddfs(start_state, is_goal_state, get_valid_moves):
    nodes_explored = 0

    for depth in range(1, 100):
        stack = [(start_state, [start_state])]
        visited = set()

        while stack:
            state, path = stack.pop()

            if state in visited:
                continue
            else:
                visited.add(state)

            nodes_explored += 1

            if is_goal_state(state):
                return nodes_explored, path

            if len(path) < depth:
                next_states = get_valid_moves(state)

                for next_state in next_states:
                    next_path = path + [next_state]
                    stack.append((next_state, next_path))

    return nodes_explored, None



def gbfs(start_state, is_goal_state, get_valid_moves):
    pq = PriorityQueue()
    visited = set()
    pq.put((heuristic(start_state), start_state, [start_state]))
    nodes_explored = 0

    while not pq.empty():
        _, state, path = pq.get()

        if state in visited:
            continue

        visited.add(state)
        nodes_explored += 1

        if is_goal_state(state):
            return nodes_explored, path

        next_states = get_valid_moves(state)

        for next_state in next_states:
            next_path = path + [next_state]
            pq.put((heuristic(next_state), next_state, next_path))

    return nodes_explored, None


def a_star(start_state, is_goal_state, get_valid_moves):
    pq = PriorityQueue()
    g_scores = {start_state: 0}
    pq.put((heuristic(start_state), start_state, [start_state]))
    nodes_explored = 0

    while not pq.empty():
        _, state, path = pq.get()

        if is_goal_state(state):
            return nodes_explored, path

        next_states = get_valid_moves(state)

        for next_state in next_states:
            g = g_scores[state] + 1

            if next_state in g_scores and g >= g_scores[next_state]:
                continue

            g_scores[next_state] = g
            f = g + heuristic(next_state)
            next_path = path + [next_state]
            pq.put((f, next_state, next_path))
            nodes_explored += 1

    return nodes_explored, None



print("BFS:")
nodes, path = bfs(start_state, is_goal_state, valid_moves)
print("Nodes explored:", nodes)
print("Path:", path)

print("IDDFS:")
nodes, path = iddfs(start_state, is_goal_state, valid_moves)
print("Nodes explored:", nodes)
print("Path:", path)

print("GBFS:")
nodes, path = gbfs(start_state, is_goal_state, valid_moves)
print("Nodes explored:", nodes)
print("Path:", path)

print("A*:")
nodes, path = a_star(start_state, is_goal_state, valid_moves)
print("Nodes explored:", nodes)
print("Path:", path)
