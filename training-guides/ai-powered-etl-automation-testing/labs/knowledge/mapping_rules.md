# Customer dimension mapping rules

## Direct move
customer_id moves from source to target with no change.
signup_date moves from source to target with no change.
credit_limit moves from source to target with no change.

## Standardization
email is trimmed and stored in lowercase.
full_name is first_name, a space, and last_name.

## Lookup
country_code is replaced by country_name from country_lookup.
IN becomes India. US becomes United States. UK becomes United Kingdom.

## Default
If status is blank, the target status is ACTIVE.

## Mandatory
customer_id, email, country_name, status, and signup_date must not be null on the current row.

## SCD Type 2
credit_limit is a tracked attribute.
When credit_limit changes, the old row is closed with is_current = N and a new current row is inserted.
Only one current row is allowed for each customer_id.

## Audit
Every target row must have load_ts and source_system = CRM.

## Fact relationship
Every fact account row must point to a current customer_sk in dim_customer.
Fact balance must match the source account balance for the same account_id and as_of_date.
