# Work through five graph traversal patterns

## Find unweighted shortest paths

Use edges A-B, A-C, B-D and C-D. Start BFS at A and mark vertices when enqueuing.

B and C get distance 1. D gets distance 2 and enters the queue only once, regardless of neighbor order.

## Count disconnected components

Use vertices A through E with undirected edges A-B and C-D. Start a traversal at each unseen vertex.

The components are {A,B}, {C,D} and {E}. Iterate over vertices so isolated E is included.

## Detect a directed cycle

Follow A to B to C to B. Keep an active set for the current DFS path and a separate completed set.

The second visit to active B closes a cycle. An edge to a completed vertex alone would not prove one.

## Peel dependencies in order

With A and B both required by C and C required by D, initialize the queue with zero-indegree vertices.

Either A or B can lead. Only release C after both have run. If the queue empties early, a cycle remains.

## Reject an odd cycle

Give vertex A one color in triangle A-B-C-A. Give both neighbors the other color.

Edge B-C now has identical endpoint colors, proving the graph is not bipartite. Restart coloring for any unseen component.
