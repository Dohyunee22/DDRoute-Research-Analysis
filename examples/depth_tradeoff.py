# Educational scheduling example.
# Not a DDRoute implementation or quantum simulator.

def schedule(initial_depths, swaps, final_gate):
    depth = list(initial_depths)

    for a, b in swaps:
        t = max(depth[a], depth[b]) + 3
        depth[a] = depth[b] = t

    a, b = final_gate
    t = max(depth[a], depth[b]) + 1
    depth[a] = depth[b] = t

    return max(depth)

initial = [0, 10, 10, 0, 0, 0, 0, 0]

# Two candidate paths in an illustrative
# eight-node coupling topology.
short_swaps = [(0, 1), (1, 2)]
long_swaps = [(0, 4), (4, 5), (5, 6), (6, 7)]

short_depth = schedule(
    initial, short_swaps, (2, 3)
)

long_depth = schedule(
    initial, long_swaps, (7, 3)
)

print("Educational scheduling example")
print("Initial depth:", max(initial))

print("Short path SWAP count:",
      len(short_swaps))
print("Short path final depth:", short_depth)

print("Long path SWAP count:",
      len(long_swaps))
print("Long path final depth:", long_depth)

assert short_depth == 17
assert long_depth == 13
assert long_depth < short_depth

print("PASS: Illustrative depth trade-off")
