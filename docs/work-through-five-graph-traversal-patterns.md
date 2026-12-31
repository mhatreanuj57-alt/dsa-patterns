# Work through five graph traversal patterns

## Find unweighted shortest paths

Use edges A-B, A-C, B-D and C-D. Start BFS at A and mark vertices when enqueuing.

B and C get distance 1. D gets distance 2 and enters the queue only once, regardless of neighbor order.

## Count disconnected components

Use vertices A through E with undirected edges A-B and C-D. Start a traversal at each unseen vertex.

The components are {A,B}, {C,D} and {E}. Iterate over vertices so isolated E is included.
