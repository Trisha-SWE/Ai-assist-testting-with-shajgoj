# AI review of the fixture baseline

## Review prompt

Review the newly written Shajgoj fixture baseline. Check assertion quality, locator reliability, synchronization, money calculations, isolation, cleanup, traceability, privacy, error handling and maintainability. Identify concrete changes in the source and separate fixture findings from unverified live browser behavior.

## AI review output

1. The discount function divides by the original price. Reject zero and inconsistent prices with a clear error instead of exposing a decimal exception or reporting a negative discount.
2. Bag restore accepts any decoded JSON. Validate SKU, quantity, stock ceiling and shape before replacing current state.
3. The basket total assertion omits both monetary values from a failure. Report expected and actual BDT amounts.
4. Every Behave scenario receives fresh catalogue and bag objects. Snapshot persistence represents model serialization only.
5. Live locator, synchronization and cleanup reviews need production page objects and normal browser runs. The navigation probe is insufficient for these checks.
6. The run archive records source content hashes because Git HEAD predates the working-tree changes. Runtime logs and screenshots should receive privacy review before publication.
