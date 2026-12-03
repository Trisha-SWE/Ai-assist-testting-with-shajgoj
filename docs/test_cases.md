# Test case inventory

The brief reports 21 P1 proposals, including 12 positive, 3 negative and 6 in the boundary section. The original cases and exact IDs are pending source recovery. P1 showed reported design traceability of 14/14.

| ID | Live test objective | Oracle |
|---|---|---|
| AUT-01 | Valid search | Relevant product title |
| AUT-02 | No results | Explicit empty results state |
| AUT-03 | Category navigation | Category breadcrumb and matching listing |
| AUT-04 | Sorting | Monotonic current prices in both modes |
| AUT-05 | Listing/detail consistency | Same SKU and selling price |
| AUT-06 | Discount computation | Current original minus selling and displayed rounded percent |
| AUT-07 | Stock handling | Unavailable status and normal add unavailable |
| AUT-08 | Guest add | Correct bag product and captured unit price |
| AUT-09 | Quantity update | Captured line and bag totals reconcile |
| AUT-10 | Reload persistence | Same bag identity and quantity after reload |
| AUT-11 | Removal | Last test item removed and explicit empty state |
| AUT-12 | Delivery shortfall | Current threshold minus eligible subtotal floored at zero |
| AUT-13 | Price filter diagnosis | Capture both price fields and compare membership under each hypothesis |

Refined offline objectives are linked in the traceability matrix. OFF-03 adds the complementary selling-inside and original-outside case.
