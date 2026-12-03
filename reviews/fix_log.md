# Three source corrections

RUN-01 and RUN-02 manifest source hashes identify the pre- and post-review revisions. Local Git HEAD still identifies the starter commit because the index is read-only.

| Source | Before | After |
|---|---|---|
| automation/model.py, discount | `saving = item["original"] - item["selling"]` immediately followed by division | Added `if item["original"] <= 0 or item["selling"] < 0 or saving < 0:` with an explicit ValueError before division |
| automation/model.py, restore | `self.lines = json.loads(snapshot)` | Decode to `lines`, validate dictionary, known SKU and integer quantity within stock, then assign `self.lines = lines` |
| features/steps/bag_steps.py, total | `assert context.bag.subtotal() == Decimal(amount)` | Store `actual = context.bag.subtotal()` and include `Expected BDT {amount}, observed BDT {actual}` on assertion failure |
