-- Run the complete file in a fresh SQLite session.
CREATE TEMP TABLE pay(payment_id TEXT, customer_id TEXT, amount REAL);
CREATE TEMP TABLE ticket(ticket_id TEXT, customer_id TEXT);
INSERT INTO pay VALUES ('P104','A017',100);
INSERT INTO ticket VALUES ('S21','A017'),('S22','A017'),('S23','A017');
SELECT SUM(amount) AS inflated FROM pay JOIN ticket USING(customer_id);
WITH p AS (SELECT customer_id,SUM(amount) AS spend FROM pay GROUP BY customer_id),
t AS (SELECT customer_id,COUNT(*) AS tickets FROM ticket GROUP BY customer_id)
SELECT customer_id,spend,COALESCE(tickets,0) AS tickets FROM p LEFT JOIN t USING(customer_id);
SELECT payment_id,COUNT(*) AS occurrences FROM pay GROUP BY payment_id
HAVING payment_id IS NULL OR COUNT(*)>1;
