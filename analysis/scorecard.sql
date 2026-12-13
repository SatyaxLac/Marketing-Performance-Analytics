-- Each observation enters each reporting dimension once. Select one dimension
-- at a time when rolling up results. Monetary fields use source currency units.
CREATE VIEW scorecard AS
WITH segments AS (
    SELECT *, 'Portfolio' AS dimension, 'All' AS segment FROM weekly
    UNION ALL SELECT *, 'Channel', Channel FROM weekly
    UNION ALL SELECT *, 'Product', Product FROM weekly
    UNION ALL SELECT *, 'Region', Region FROM weekly
    UNION ALL SELECT *, 'Quarter', Quarter FROM weekly
), totals AS (
    SELECT dimension, segment, COUNT(*) AS weeks,
           SUM(Spend) AS spend, SUM(Revenue) AS revenue,
           SUM(Impressions) AS impressions, SUM(Clicks) AS clicks,
           SUM(Conversions) AS conversions
    FROM segments
    GROUP BY dimension, segment
)
SELECT *,
       ROUND(100.0 * clicks / NULLIF(impressions, 0), 2) AS ctr_pct,
       ROUND(100.0 * conversions / NULLIF(clicks, 0), 2) AS cvr_pct,
       ROUND(1.0 * spend / NULLIF(clicks, 0), 2) AS cpc,
       ROUND(1.0 * spend / NULLIF(conversions, 0), 2) AS cost_per_conversion,
       ROUND(1.0 * revenue / NULLIF(spend, 0), 2) AS roas,
       ROUND(100.0 * (revenue - spend) / NULLIF(spend, 0), 2) AS return_on_spend_pct
FROM totals;
