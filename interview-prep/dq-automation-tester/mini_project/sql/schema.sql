CREATE TABLE raw_orders (
  order_id TEXT,
  customer_id TEXT,
  order_ts TEXT,
  status TEXT,
  amount TEXT,
  currency TEXT,
  payload_json TEXT
);

CREATE TABLE raw_payments (
  payment_id TEXT,
  order_id TEXT,
  paid_ts TEXT,
  amount TEXT,
  currency TEXT,
  method TEXT
);

CREATE TABLE reject_orders (
  order_id TEXT,
  reason TEXT,
  raw_amount TEXT
);

CREATE TABLE stg_orders (
  order_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  order_ts_utc TEXT NOT NULL,
  business_date TEXT NOT NULL,
  status TEXT NOT NULL,
  amount_cents INTEGER NOT NULL,
  currency TEXT NOT NULL,
  item_count INTEGER NOT NULL
);

CREATE TABLE stg_payments (
  payment_id TEXT PRIMARY KEY,
  order_id TEXT NOT NULL,
  paid_ts_utc TEXT NOT NULL,
  business_date TEXT NOT NULL,
  amount_cents INTEGER NOT NULL,
  currency TEXT NOT NULL,
  method TEXT NOT NULL
);

CREATE TABLE dim_customer (
  customer_sk INTEGER PRIMARY KEY,
  customer_id TEXT NOT NULL,
  email TEXT,
  tier TEXT,
  effective_from TEXT NOT NULL,
  effective_to TEXT,
  is_current INTEGER NOT NULL
);

CREATE TABLE fact_orders (
  order_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  customer_sk INTEGER,
  business_date TEXT NOT NULL,
  status TEXT NOT NULL,
  amount_cents INTEGER NOT NULL,
  currency TEXT NOT NULL,
  loaded_at TEXT NOT NULL
);

CREATE TABLE fact_payments (
  payment_id TEXT PRIMARY KEY,
  order_id TEXT NOT NULL,
  business_date TEXT NOT NULL,
  amount_cents INTEGER NOT NULL,
  currency TEXT NOT NULL,
  loaded_at TEXT NOT NULL
);

CREATE TABLE batch_control (
  batch_id TEXT PRIMARY KEY,
  business_date TEXT NOT NULL,
  source_order_count INTEGER NOT NULL,
  accepted_order_count INTEGER NOT NULL,
  rejected_order_count INTEGER NOT NULL,
  source_payment_count INTEGER NOT NULL,
  loaded_at TEXT NOT NULL,
  observed_order_columns TEXT NOT NULL
);

CREATE TABLE daily_revenue (
  business_date TEXT PRIMARY KEY,
  revenue_cents INTEGER NOT NULL
);
