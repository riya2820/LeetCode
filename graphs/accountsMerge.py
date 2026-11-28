class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        visited = set()
        result = []

        for email in accounts:                  # every email, including lone ones like c
            if email in visited:
                continue                         # skip it
            
            # start a new group
            stack = [email[0]]
            visited.add(e)                # mark when you PUSH, not when you pop
            group = []

            while stack:
                node = stack.____()
                group.append(____)

                for nb in graph[____]:
                    if nb not in visited:
                        visited.add(____)
                        stack.append(____)

            # stack is empty, so this group is one person
            name = ____
            result.append([name] + ____)     # remember: emails must be sorted

A = Solution()
accounts = [["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
print(A.accountsMerge(accounts))