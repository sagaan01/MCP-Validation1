-- Named checks used by the Python suite. Each query returns failing rows.
-- Bind :business_date so the warehouse scan stays on one day.

-- DQ-B01 source orders missing from the fact table
-- name: missing_fact_orders
SELECT r.order_id
FROM raw_orders r
LEFT JOIN fact_orders f ON f.order_id = r.order_id
WHERE f.order_id IS NULL
  AND r.order_id NOT IN (SELECT order_id FROM reject_orders WHERE order_id IS NOT NULL);

-- DQ-B02 required fact fields
-- name: null_fact_fields
SELECT order_id
FROM fact_orders
WHERE business_date = :business_date
  AND (customer_id IS NULL OR status IS NULL OR amount_cents IS NULL OR currency IS NULL);

-- DQ-B03 duplicate fact keys
-- name: duplicate_fact_orders
SELECT order_id, COUNT(*) AS cnt
FROM fact_orders
GROUP BY order_id
HAVING COUNT(*) > 1;

-- DQ-B05 payment without an order
-- name: orphan_payments
SELECT p.payment_id, p.order_id
FROM fact_payments p
LEFT JOIN fact_orders o ON o.order_id = p.order_id
WHERE p.business_date = :business_date
  AND o.order_id IS NULL;

-- DQ-I01 duplicate raw orders, window form
-- name: duplicate_raw_orders
SELECT order_id, customer_id, rn
FROM (
  SELECT
    order_id,
    customer_id,
    ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_ts, customer_id) AS rn
  FROM raw_orders
  WHERE order_id IS NOT NULL
) ranked
WHERE rn > 1;

-- DQ-I02 revenue reconciliation for one business date
-- name: revenue_mismatch
SELECT
  o.business_date,
  SUM(o.amount_cents) AS order_cents,
  SUM(p.amount_cents) AS payment_cents
FROM fact_orders o
JOIN fact_payments p ON p.order_id = o.order_id
WHERE o.business_date = :business_date
  AND o.status IN ('PAID', 'SHIPPED')
GROUP BY o.business_date
HAVING SUM(o.amount_cents) <> SUM(p.amount_cents);

-- DQ-I03 invalid status
-- name: invalid_status
SELECT order_id, status
FROM fact_orders
WHERE business_date = :business_date
  AND status NOT IN ('NEW', 'PAID', 'SHIPPED', 'CANCELLED');

-- DQ-A03 SCD Type 2: more than one current row
-- name: scd_multiple_current
SELECT customer_id, COUNT(*) AS current_rows
FROM dim_customer
WHERE is_current = 1
GROUP BY customer_id
HAVING COUNT(*) > 1;

-- DQ-A03 SCD Type 2: overlapping history
-- name: scd_overlap
SELECT a.customer_id, a.customer_sk, b.customer_sk
FROM dim_customer a
JOIN dim_customer b
  ON a.customer_id = b.customer_id
 AND a.customer_sk < b.customer_sk
 AND a.effective_from < COALESCE(b.effective_to, '9999-12-31')
 AND b.effective_from < COALESCE(a.effective_to, '9999-12-31');

-- Source keys absent from target
-- name: orders_only_in_source
SELECT order_id FROM raw_orders WHERE order_id IS NOT NULL
EXCEPT
SELECT order_id FROM fact_orders;
