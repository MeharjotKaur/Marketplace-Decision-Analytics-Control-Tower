# Verified analytical findings

All figures below were calculated from the complete public Olist dataset through the repository pipeline. They are descriptive findings, not causal claims.

## Portfolio overview

- The source contains **99,441 orders**, of which **96,478** are marked delivered.
- Order-item GMV is approximately **R$13.59 million**. Total recorded customer payments are approximately **R$16.01 million**; the difference reflects freight and the different grains of payment and item tables.
- The operational cancellation/unavailable rate is **1.24%**.
- Average purchase-to-delivery time is **12.56 days**.
- The overall order-level review score is **4.09/5**.

## Delivery experience is the clearest management signal

- **7.87%** of all orders were delivered after their estimated date.
- Delivered orders that were not late averaged **4.29/5** in review score.
- Late delivered orders averaged only **2.57/5**.
- This is a strong descriptive association and supports prioritising delivery reliability. It does not, by itself, establish that delay caused every low score.
- February and March 2018 recorded particularly high late-delivery rates of **15.59%** and **20.75%**, respectively, compared with **5.20%** in April 2018.

## Revenue and product mix

- `health_beauty` generated the largest item GMV at approximately **R$1.26 million**.
- It was followed by `watches_gifts` at approximately **R$1.21 million** and `bed_bath_table` at approximately **R$1.04 million**.
- Among categories with at least 500 orders, `electronics` had the highest observed late-delivery rate at approximately **9.61%**.

## Geography

- São Paulo represented the largest market, with approximately **41,375 orders** and **R$5.20 million** in item GMV.
- Rio de Janeiro and Minas Gerais followed with approximately **R$1.82 million** and **R$1.59 million**.
- These results should be interpreted as absolute contribution, not state-level penetration, because population and marketplace exposure are not controlled.

## Seller management

- The ten highest-GMV sellers generated approximately **13.15%** of item GMV.
- The highest 100 sellers generated approximately **45.06%**, demonstrating meaningful seller concentration without complete dependence on a very small group.
- The management scorecard ranks only sellers with at least 20 orders, preventing extremely small sellers from appearing artificially excellent because of one or two successful deliveries.
- The composite score uses 20% order volume, 20% GMV, 30% review performance and 30% delivery reliability. It is a transparent prioritisation mechanism, not a universal measure of seller quality.

## Customer repeat behaviour

- The dataset contains **96,096 unique customers** at the customer-unique-ID level.
- Only **2,997**, or approximately **3.12%**, placed more than one order during the observation window.
- This suggests a retention opportunity, but the dataset does not reveal whether customers could have returned through unmatched identities or outside the observation period.

## Recommended management actions

1. Investigate the operational conditions behind the February-March 2018 late-delivery spike by seller state, customer state, product category and freight burden.
2. Use the seller scorecard to separate high-volume intervention candidates from low-volume sellers with insufficient evidence.
3. Protect service levels in the largest GMV categories, particularly `health_beauty`, `watches_gifts` and `bed_bath_table`.
4. Examine repeat-purchase initiatives, but first validate customer identity quality and observation-window effects.
5. Treat anomaly flags as investigation triggers and retain human review before management action.

