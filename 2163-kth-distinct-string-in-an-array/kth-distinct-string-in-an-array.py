from collections import Counter
from typing import List


class Solution:

  def kthDistinct(self, arr: List[str], k: int) -> str:
    # Step 1: Count occurrences of each string
    counts = Counter(arr)

    # Step 2: Iterate through arr in order to find the kth string with a count of 1
    for s in arr:
      if counts[s] == 1:
        k -= 1
        if k == 0:
          return s

    return ""
