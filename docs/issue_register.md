# ISS-SHJ-001 · Price range basis clarification

Historical observation in the brief. Laneige Radian-C Sun Cream SPF50+ PA++++ 10 ml was listed at BDT 350 original and BDT 299 selling. It appeared in both BDT 300–800 and BDT 300–969. Both observations fit original-price filtering. Intended behavior is open.

| Original inside | Selling inside | Example original / selling | Range | Expected under original basis | Expected under selling basis |
|---|---|---|---|---|---|
| Yes | No | 350 / 299 | 300–800 | Include | Exclude |
| No | Yes | 450 / 335 | 300–400 | Exclude | Include |
| Yes | Yes | 350 / 299 | 299–350 | Include | Include |
| No | No | 450 / 335 | 100–200 | Exclude | Exclude |

The complementary row is a refined design case. Product prices and current catalogue membership require fresh capture before a live assertion.
