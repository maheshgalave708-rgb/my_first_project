def calculate_need(maximum, allocation):
    need = []

    for i in range(len(maximum)):
        row = []

        for j in range(len(maximum[i])):
            row.append(
                maximum[i][j] - allocation[i][j]
            )

        need.append(row)

    return need


def bankers_algorithm(available, allocation, maximum):

    processes = len(allocation)
    resources = len(available)

    need = calculate_need(maximum, allocation)

    work = available.copy()
    finish = [False] * processes
    safe_sequence = []

    while len(safe_sequence) < processes:

        found = False

        for i in range(processes):

            if not finish[i]:

                if all(
                    need[i][j] <= work[j]
                    for j in range(resources)
                ):

                    for j in range(resources):
                        work[j] += allocation[i][j]

                    safe_sequence.append(i)
                    finish[i] = True
                    found = True

        if not found:
            return False, []

    return True, safe_sequence