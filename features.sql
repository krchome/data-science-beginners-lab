WITH totals AS (
    SELECT customer_id,
           SUM(CASE WHEN period = 'prior' THEN amount ELSE 0 END) AS prior_spend,
           SUM(CASE WHEN period = 'recent' THEN amount ELSE 0 END) AS recent_spend
    FROM payments
    GROUP BY customer_id
)
SELECT *, 100.0 * (recent_spend - prior_spend) / NULLIF(prior_spend, 0) AS change_pct
FROM totals ORDER BY customer_id;
