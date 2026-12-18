3 Missionaries and 3 Cannibals 


--General Information--

The program is implemented on python and using the following Data Structures and Algorithms:
The algorithms in the program are:
  BFS, IDDFS, GBFS, A*.
Data Structures:
Queue: Used in BFS
Stack: Used in IDDFS 
PriorityQueue: Used in GBFS & A* to prioritize states based on the heuristic.

--State Space Representation --

The states in the program represent as a tuple (m,c,b) where:
m = The number of missionaries on the left side of the river
c = The number of cannibals on the left side of the river
b = represent the position of the boat. 0 is the right side and 1 is the left side
The starting tuple is (3,3,1) and the goal state is (0,0,0)

Transitions are created in the valid_moves method. when we generate all possible and valid states from current state.

thw valid moves are:
1) Moving one Missionary frim one side to another.
2)  Moving one canibal frim one side to another.
3) Moving two Missionaries frim one side to another.
4) Moving two cannibals frim one side to another.

--HEURISTICS--

A* & GBFS using the same heuristic function.
The heuristic takes the maximum between the missionaries and cannibals, based on the boat location.since the boat can
carry at most to persons the function divide it by 2.
The heuristic is consistent since the estimated cost is always lower or equal to the actual cost. and the heuristic 
never overestimates the cost.
The heuristic is admissible becuase  the boat can only carry a maximum of two persons, the heuristic function divides
the maximum of M or C by 2.

than the heuristic function make sure that the estimated cost is always less  or equal to the  cost of moving from the
current state to the goal state. It never generate a higher cost than what is actually need to get to goal. that's why 
the heuristic function is admissible.

--Optimal Paths--

BFS: BFS always find the optimal path if there is an optimal path. since it founds a path here so it's the optimal path.

IDDFS: The algorithm is like DFS but smarter. It searching deeper and deeper, but not too deep. 
It  goes further and further until it finds the goal. so if there is a path it will find the optimal path. so also this 
path is the optimal path.

GBFS: Not always find the best path. on this case it's the optimal path but i couldn't find a way to prove it.

A*: Since the heuristic function is consistent and admissible the path is an optimal path.

-- how to run the program --

To run the program, execute the following command:

python main.py

The program will display the results for each algorithm: BFS,IDDFS, GBFS, and A*.


