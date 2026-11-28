"""
Wildcard pattern matching

    '?' – matches any single character.
    '*' – matches any sequence of characters (including the empty sequence).
"""


class Solution:
    def wildCard(self, text, pattern):

        memory = []

        for i in range(len(pattern) + 1):
            currRow = []
            for j in range(len(text) + 1):
                currRow.append(False)
            memory.append(currRow)

        memory[0][0] = True

        # if the pattern is only stars that matches
        for row in range(1, len(pattern) + 1):

            if pattern[row - 1] == "*":
                memory[row][0] = memory[row - 1][0]


        for i in range(1, len(pattern) + 1):
            for j in range(1, len(text) + 1):

                """
                Cases : 
                    1. The pattern and string matches -> mem[i - 1][j - 1]
                    2. The pattern is "?"  mem[i - 1][j - 1]
                    3. The pattern is "*"
                """

                if pattern[i - 1] == "?" or pattern[i - 1] == text[j - 1]:
                    memory[i][j] = memory[i - 1][j - 1]

                elif pattern[i - 1] == "*":
                    """
                    we have two options here to get true here :
                        1. memory[pattern - 1][text] <-- * not used and we see if the pattern till last char was matching
                        2. memory[pattern][text - 1] <--- * used to match the current char and we moved to prev char in text, * still active
                    """
                    memory[i][j] = memory[i - 1][j] or memory[i][j - 1]



        i, j = len(pattern), len(text)
        return memory[i][j]

s = Solution()
print(s.wildCard(text = "abcde", pattern = "a?c*"))
print(s.wildCard( text = "baaabab", pattern = "a*ab"))
print(s.wildCard(text = "abc", pattern = "*"))
