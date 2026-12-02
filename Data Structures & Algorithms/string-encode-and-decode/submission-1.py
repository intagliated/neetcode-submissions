from typing import List


class Solution:

    def encode(self, strs: List[str]) -> str:
        """
        Encodes a list of strings to a single string using length-prefix encoding.
        Format: <length>#<string><length>#<string>...
        """
        parts = []
        for s in strs:
            parts.append(f"{len(s)}#{s}")
        return "".join(parts)

    def decode(self, encoded_string: str) -> List[str]:
        """
        Decodes a length-prefixed encoded string back to the original list.
        """
        result = []
        i = 0
        n = len(encoded_string)

        while i < n:
            # Find the '#' delimiter that marks the end of the length prefix
            j = i
            while j < n and encoded_string[j] != '#':
                j += 1

            # Parse the length
            length = int(encoded_string[i:j])

            # Extract the string of that exact length
            start = j + 1
            end = start + length
            result.append(encoded_string[start:end])

            # Move to the next segment
            i = end

        return result


# ---------- Test cases ----------
if __name__ == "__main__":
    sol = Solution()

    tests = [
        ["Hello", "World"],
        ["", "abc", "#", "a#b", "123"],
        [],
        ["Hello\nWorld", "123#456", "emoji😀test"],
        ["", ""],                      # multiple empty strings
        ["a" * 1000],                  # long string
        ["#", "##", "###"],            # strings that are only delimiters
    ]

    for i, strs in enumerate(tests, 1):
        encoded = sol.encode(strs)
        decoded = sol.decode(encoded)
        status = "✅" if decoded == strs else "❌"
        print(f"Test {i} {status}: {strs!r} -> {encoded!r} -> {decoded!r}")