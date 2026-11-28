from collections import defaultdict


def count_groups(n: int, links: list[list[int]]) -> int:
    """Part 1: return how many separate groups of businesses there are."""

    # Step 1: build the graph (same as 1971)
    graph = defaultdict(list)
    for a, b in links:
        graph[a].append(b)
        graph[b].append(a)

    # Step 2: outer loop over every business
    visited = set()
    groups = 0
    stack = [0]

    for num in range(n):
        if num in visited:
            continue
        else:
            groups += 1
            visited.add(num)
            stack = [num]

            while stack:
                node = stack.pop()
                for neighbor in graph[node]:
                    if neighbor not in visited:
                        stack.append(neighbor)
                        visited.add(neighbor)
                
    return groups


def list_groups(n: int, links: list[list[int]]) -> list[list[int]]:
    """Part 2: return the actual groups, each one sorted."""

    graph = defaultdict(list)
    for a, b in links:
        graph[a].append(b)
        graph[b].append(a)

    visited = set()
    result = []

    for num in range(n):
        if num in visited:
            continue

        stack = [num]
        visited.add(num)
        group = []

        while stack:
            node = stack.pop()
            group.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        
        result.append(sorted(group))
        group = []

    return result


if __name__ == "__main__":
    # Part 1 tests
    print(count_groups(5, [[0, 1], [1, 2], [3, 4]]), "expected 2")
    print(count_groups(4, [[0, 1]]), "expected 3")
    print(count_groups(3, []), "expected 3")

    # Part 2 tests (order of groups doesn't matter)
    print(list_groups(5, [[0, 1], [1, 2], [3, 4]]), "expected [[0, 1, 2], [3, 4]]")
    print(list_groups(4, [[0, 1]]), "expected [[0, 1], [2], [3]]")
    print(list_groups(3, []), "expected [[0], [1], [2]]")