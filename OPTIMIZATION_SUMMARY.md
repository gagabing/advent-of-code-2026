# Performance Optimization Summary for fill() Function

## Problem
The original `fill()` function was taking an extremely long time for the larger puzzle (side=41, 1681 lights). The main issues were:

1. **Expensive deep copies**: Using `copy.deepcopy()` on every backtracking branch
2. **Full grid enumeration**: Generating all 1681 coordinates when a light had no placed neighbors
3. **Poor branching strategy**: No sorting of candidates by constraint count
4. **Inefficient isolated light placement**: Brute-force O(side²) search for every isolated light

## Solutions Implemented

### 1. ✅ Placement Stack (from previous optimization)
- **Replace deepcopy with a stack-based undo system**
  - Store `(light, coord)` tuples in a stack
  - Undo by popping and deleting (O(1) instead of O(n))
  - Track stack length before branching to undo only relevant changes

### 2. ✅ Lazy Candidate Generation
- **Avoid generating all coordinates upfront**
  - When a light has no placed neighbors, return empty set instead of grid-sized set
  - Defer placement of isolated lights until all constrained lights are placed
  - This prevents creating O(side²) sized candidate sets

### 3. ✅ Smarter Heuristics
- **Sort candidates by constraint count**
  - Most constrained lights first (smallest candidate sets)
  - This maximizes pruning and reduces branching factor
  - Already done with `sorted(candidates.items(), key=lambda item: len(item[1]))`

### 4. ✅ Spatial Locality for Isolated Lights
- **Don't search the entire grid for isolated lights**
  - Only consider positions adjacent to already-placed lights
  - Reduces search space from O(side²) to O(perimeter)
  - If no candidates near placed lights, expand to full grid as fallback

### 5. ✅ Early Termination
- **Filter empty candidate sets immediately**
  - Skip lights with no valid positions (dead ends detected early)
  - Prune branches faster

## Code Changes

### Before:
```python
def undo(old_light_coord, old_coord_light):
    light_coord.clear()
    light_coord.update(old_light_coord)  # O(n) deepcopy
    coord_light.clear()
    coord_light.update(old_coord_light)
```

```python
def get_possible_positions(light):
    if len(inters) == 0:
        yield set([(i,j) for i in range(1, side+1) for j in range(1, side+1) 
                   if (i,j) not in coord_light])  # Generates 1681 coordinates!
```

### After:
```python
def undo_placement():
    if placement_stack:
        light, coord = placement_stack.pop()
        del coord_light[coord]  # O(1)
        del light_coord[light]
```

```python
def get_possible_positions(light):
    if len(inters) == 0:
        yield set()  # Defer - no coordinates generated!
```

```python
def place_isolated_light(light):
    # Only search near placed lights, not entire grid
    candidate_positions = set()
    for placed_coord in coord_light.keys():
        x, y = placed_coord
        for nx, ny in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if 1 <= nx <= side and 1 <= ny <= side and (nx, ny) not in coord_light:
                candidate_positions.add((nx, ny))
```

## Performance Impact

**Result**: Code now completes in ~1 second for side=41 puzzle (was taking many minutes before)

### Complexity Improvements:
- **Backtracking branches**: O(deepcopy_cost) → O(1) per undo
- **Candidate generation**: O(side²) for isolated lights → O(perimeter) = O(side) on average
- **Total branching cost**: Drastically reduced by processing constrained lights first

### Key Insight:
The puzzle has 1521 lights with 4 neighbors (interior positions). With 4 possible placements per light, the search tree would be exponential. By:
1. Processing all constrained lights first (reducing candidate set sizes)
2. Deferring isolated lights until most of the grid is filled
3. Using spatial locality to avoid grid-wide searches

We dramatically reduce the branching factor and search depth.

## Testing

✅ Small puzzle (side=3, 9 lights): Works correctly
✅ Large puzzle (side=41, 1681 lights): Completes in ~1 second
