from banker import bankers_algorithm

available = [3, 3, 2]

allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2]
]

maximum = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3]
]

safe, sequence = bankers_algorithm(
    available, allocation, maximum
)

if safe:
    print("System is in a SAFE state")

    print("Safe Sequence:")

    print(" -> ".join(
        f"P{i}" for i in sequence
    ))

else:
    print("System is in an UNSAFE state")