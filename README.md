# Animal Leg Count in the Forest

## Problem
Given a list of animal names, return how many have exactly four legs.

## Clarifying Questions
1. Are animal names case-sensitive (e.g., "Lion" vs "lion")?
2. What do we do with unknown animals not in the provided list?
3. Can the list contain invalid values (None, numbers)?
4. What should happen for an empty list?

## Assumptions
- Normalize inputs by trimming whitespace and converting to lowercase
- Ignore unknown animals
- Ignore non-string items
- If the input list itself is None, raise TypeError

## Approach
- Store all four-legged animals in a set for fast lookup.
- Loop through the list once and count matches.

## Flowchart
Start -> count=0 -> for each animal -> normalize -> in set?
Yes: count++  No: continue -> return count

## Complexity
- Time: O(n) where n is the number of animals
- Space: O(1) (set is constant size)

## Run Tests
pip install pytest
pytest
