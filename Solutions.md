# Answer key

## Knowledge checks

1. B. Counts measure workload. A rate with a consistent starting population lets us compare risk.
2. A. Aggregate each source by customer before joining. A one-to-many join repeats payment values.
3. C. The model found 60 subsequent cancellations among 100 selected. Prevention requires evidence from an intervention.
4. B. The 0.80 threshold generates 18 alerts, within the limit of 20. The other threshold generates 59.
5. C. The straight line has the lowest test MAE of the three fits in the small example.
6. B. Reconcile a known refund with the source system before relying on the generated query.

## Extra practice

1. The inflated total becomes $400. The correctly aggregated total remains $100, with four tickets. DISTINCT on amounts would collapse legitimate equal payments.
2. The conflicting ID assertion fails. Quarantine the inconsistent records and reconcile them against the source before summing.
3. The top 50 contain 29 later cancellations. Precision is 29/50 or 58%. Recall is 29/162 or about 17.9%. The evaluation cohort and its outcomes are fixed. The smaller list changes only who is selected.
4. Break-even reduction is 3.50/80 or 4.375 percentage points. The point estimate implies a $300 loss on 1,000 assignments. Revisit the cost or run a further test before scaling.
5. At 0.80 the simplified cost is 2 × 400 + 10 × 5 = $850. At 0.50 it is 1 × 400 + 50 × 5 = $650. Only the higher threshold fits the review limit. Investigate an intermediate threshold or a queue ordered by estimated loss.
6. Predicted price is (100 + 2 × 140) × $1,000 = $380,000. Residual is +$12,000. Consider location and condition and validate on a larger, recent sample.
7. Costs are $102, $45 and $38 for buffers of zero, four and eight. Eight wins in this particular week. Retest on enough fresh weeks to cover different conditions.
8. Example briefing for the bakery owner. The same weekday last week reduced average error from 22.86 loaves to 4.29. Test four extra loaves per day for a month while counting waste and unmet requests. If the shortage penalty is higher than we assumed, consider the eight-loaf buffer.
