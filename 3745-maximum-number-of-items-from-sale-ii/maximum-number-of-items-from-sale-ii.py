from typing import List


class Solution:

  def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
    n = len(items)

    freq = [0] * (n + 1)
    for factor, _ in items:
      freq[factor] += 1

    multiple_count = [0] * (n + 1)
    for f in range(1, n + 1):
      if freq[f] > 0:
        for mult in range(f, n + 1, f):
          multiple_count[f] += freq[mult]

    bundles = []
    min_price = float("inf")
    for factor, price in items:
      max_free = multiple_count[factor] - 1
      bundles.append((price, max_free))
      if price < min_price:
        min_price = price

    bundles.sort(key=lambda x: x[0])

    total_copies = 0
    rem_budget = budget
    last_tier2_price = -1

    for price, count in bundles:
      if count == 0:
        continue
      if price >= 2 * min_price:
        break
      if rem_budget < price:
        break

      take = min(count, rem_budget // price)
      if take > 0:
        total_copies += take * 2
        rem_budget -= take * price
        last_tier2_price = price

    extra_singles = rem_budget // min_price
    total_copies += extra_singles
    rem_budget %= min_price

    if last_tier2_price != -1 and rem_budget + last_tier2_price >= 3 * min_price:
      total_copies += 1

    return total_copies
