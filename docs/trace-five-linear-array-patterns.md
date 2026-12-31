# Trace five linear array patterns

## Find a pair in sorted order

For [1, 3, 5, 8] and target 8 start at both ends. Nine is too large, so discard 8. Six is too small, so discard 1.

Three plus five gives eight. Each step removes a candidate, giving linear time and constant extra space.

## Maintain a fixed window sum

Find the best two adjacent values in [4, -2, 7, 3]. Start with 2, then subtract the outgoing value and add the incoming value.

The sums are 2, 5 and 10. Initialize the best from the first window so all-negative arrays work.
