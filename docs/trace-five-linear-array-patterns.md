# Trace five linear array patterns

## Find a pair in sorted order

For [1, 3, 5, 8] and target 8 start at both ends. Nine is too large, so discard 8. Six is too small, so discard 1.

Three plus five gives eight. Each step removes a candidate, giving linear time and constant extra space.
