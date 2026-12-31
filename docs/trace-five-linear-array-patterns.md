# Trace five linear array patterns

## Find a pair in sorted order

For [1, 3, 5, 8] and target 8 start at both ends. Nine is too large, so discard 8. Six is too small, so discard 1.

Three plus five gives eight. Each step removes a candidate, giving linear time and constant extra space.

## Maintain a fixed window sum

Find the best two adjacent values in [4, -2, 7, 3]. Start with 2, then subtract the outgoing value and add the incoming value.

The sums are 2, 5 and 10. Initialize the best from the first window so all-negative arrays work.

## Count zero sum intervals

Start with prefix frequency {0: 1}. Scan [2, -2, 2] and look up each running sum before incrementing its frequency.

The prefixes 2, 0 and 2 contribute 0, 1 and 1. Both overlapping zero-sum intervals count.

## Track the best ending sum

For [-4, 3, -1, 5, -9], choose between starting at each element and extending the preceding sum.

The ending sums are -4, 3, 2, 7 and -2. Keep the maximum 7 even after the final drop.

## Resolve next greater values

Scan [3, 1, 4, 4] with a stack of unresolved indices. Pop while the top value is strictly smaller than the current value.

The first 4 resolves both 1 and 3. Neither 4 has a greater successor. Equal values must stay on the stack.
