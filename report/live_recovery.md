# Integrated live storefront recovery

Chrome 158.0.8127.89 ran five independent Playwright scenarios serially. Each had a fresh guest context. No checkout, payment, login or review submission occurred. The guest item remained confined to its disposable browser context. Original browser observations and failed attempts are preserved separately.

| ID | Scenario | Outcome | Observed URL |
| --- | --- | --- | --- |
| LIVE-01 | valid_search | passed | https://shop.shajgoj.com/shop?query=sunscreen |
| LIVE-02 | unknown_search | passed | https://shop.shajgoj.com/shop?query=xyzabc123 |
| LIVE-03 | category | passed | https://shop.shajgoj.com/product-category/skin |
| LIVE-04 | product_price | passed | https://shop.shajgoj.com/product/dot-key-vitamin-c-e-sunscreen-spf-50-pa |
| LIVE-05 | guest_bag | passed | https://shop.shajgoj.com/product/dot-key-vitamin-c-e-sunscreen-spf-50-pa |

The category check covers Skin and visible product content. The price scenario compares current listing and detail values and reconciles discount arithmetic. The bag check confirms the selected product in the side panel. The full category hierarchy, mixed-brand bag calculation and all other original proposed live objectives remain outside this run.

[JSON](../results/SHAJGOJ-LIVE/RECOVERY-RUN-01/live.json) · [JUnit](../results/SHAJGOJ-LIVE/RECOVERY-RUN-01/junit.xml)
