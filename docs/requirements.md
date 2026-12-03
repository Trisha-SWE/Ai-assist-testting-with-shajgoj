# Requirements baseline

This is a reconstruction from the project brief. The original P1 text and screenshot files are required for exact transcription and individual evidence verification.

## User stories

1. As a shopper, I want to search the catalogue so I can locate relevant products.
2. As a shopper, I want to navigate categories, filter and sort so I can narrow the catalogue.
3. As a shopper, I want to inspect an item’s identity, details and availability so I know what is offered.
4. As a shopper, I want to understand displayed savings and bundle costs so I can compare prices.
5. As a guest shopper, I want to manage my bag so I can check quantities and totals.
6. As a guest shopper, I want to see brand delivery eligibility so I can understand the displayed shortfall.

## Functional requirements and acceptance criteria

| ID | Feature | Requirement | Candidate acceptance criterion |
|---|---|---|---|
| FR-01 | F01 | Search by keyword | A relevant sample appears for sunscreen |
| FR-02 | F01 | Show empty and no-result states | An unmatched query shows the empty state and blank input follows the catalogue policy |
| FR-03 | F01 | Navigate category hierarchy | Skin > K-Beauty > Sunscreen yields a sunscreen listing |
| FR-04 | F01 | Filter by price | Listings follow the approved inclusive price basis |
| FR-05 | F01 | Filter by brand | Listed products match the chosen brand |
| FR-06 | F01 | Remove and reset filters | Removing one filter preserves other filters and reset restores the catalogue |
| FR-07 | F01 | Sort by selling price | Captured prices are monotonic in the selected direction |
| FR-08 | F02 | Show product identity and consistent price | SKU, item identity and prices match the selected listing |
| FR-09 | F02 | Show discounts and bundle totals | Savings reconcile with current prices and bundle components sum correctly |
| FR-10 | F02 | Display availability and information | Unavailable items lack the ordinary add action and information remains accessible |
| FR-11 | F03 | Add guest items | The bag identifies the item and shows a quantity and price |
| FR-12 | F03 | Update quantities and arithmetic | Line totals and bag total reconcile and decrement stops at one |
| FR-13 | F03 | Preserve and remove bag items | Reload retains the item and final removal displays the empty bag |
| FR-14 | F03 | Compute brand delivery eligibility | Only eligible brand items count toward the threshold |

## Candidate business rules

1. Search should surface relevant matches.
2. Unmatched input should display a clear empty state.
3. Price filtering should use one approved price basis.
4. Range endpoints are assumed inclusive in fixtures.
5. Selected brand determines brand filter membership.
6. Selling prices should be monotonic in the chosen sort direction.
7. Savings equal original minus selling price.
8. Unavailable products suppress normal add-to-bag.
9. Guest line totals equal unit price multiplied by quantity.
10. Brand shortfall is the positive difference between threshold and eligible subtotal.

## Ambiguity records

1. Is search case-insensitive? Keep the relevant oracle provisional until confirmed.
2. How are typographical variants matched? Keep the relevant oracle provisional until confirmed.
3. Should a blank query open the general catalogue? Keep the relevant oracle provisional until confirmed.
4. Which price field drives filtering? Keep the relevant oracle provisional until confirmed.
5. Are range endpoints inclusive? Keep the relevant oracle provisional until confirmed.
6. Can shoppers select multiple brands at once? Keep the relevant oracle provisional until confirmed.
7. When does Clear all appear? Keep the relevant oracle provisional until confirmed.
8. How are equal prices ordered? Keep the relevant oracle provisional until confirmed.
9. What rounding governs discount percentages? Keep the relevant oracle provisional until confirmed.
10. What browser storage lifetime defines persistence? Keep the relevant oracle provisional until confirmed.
11. Which offers and items qualify toward a brand threshold? Keep the relevant oracle provisional until confirmed.
