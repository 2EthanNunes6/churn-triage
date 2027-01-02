-- First I am just getting an overview of the data

SELECT *
FROM raw_sales
LIMIT 10;

-- One row is one product on one invoice.

SELECT COUNT(*)      AS total_rows,
       COUNT(DISTINCT invoice) AS total_invoices
FROM raw_sales;

-- Result: 1,067,371 rows but only 53,628 invoices, about 20 rows per invoice.
-- One row is one product on one invoice, so counting rows would overcount orders.

-- QUESTION: For each Excel sheet, what is the date of its first and last sale?
SELECT source_sheet,
       MIN(invoicedate) AS first_day,
       MAX(invoicedate) AS last_day
FROM raw_sales
GROUP BY source_sheet
ORDER BY first_day;

-- RESULT: The first sheet ends Dec 9, 2010, but the second starts Dec 1, 2010.
-- SO WHAT: Both sheets cover Dec 1 to 9, so orders from those days could be
--          counted twice and make total sales too high.