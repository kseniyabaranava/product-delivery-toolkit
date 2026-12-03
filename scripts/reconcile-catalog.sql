WITH
expected(sku, quantity) AS (
    VALUES ('A', 0), ('B', 2), ('C', 8)
),
cases(name) AS (
    VALUES ('first import'), ('retry')
),
observed(case_name, sku, quantity) AS (
    VALUES
        ('first import', 'A', 0),
        ('first import', 'B', 2),
        ('first import', 'C', 8),
        ('retry', 'A', 0),
        ('retry', 'B', 2),
        ('retry', 'C', 8),
        ('retry', 'A', 0),
        ('retry', 'C', 8)
),
findings(case_name, sku, problem) AS (
    SELECT cases.name, expected.sku, 'missing'
    FROM cases CROSS JOIN expected
    WHERE NOT EXISTS (
        SELECT 1 FROM observed
        WHERE observed.case_name = cases.name AND observed.sku = expected.sku
    )
    UNION ALL
    SELECT observed.case_name, observed.sku, 'unexpected'
    FROM observed
    WHERE NOT EXISTS (SELECT 1 FROM expected WHERE expected.sku = observed.sku)
    UNION ALL
    SELECT observed.case_name, observed.sku, 'duplicate'
    FROM observed
    GROUP BY observed.case_name, observed.sku
    HAVING COUNT(*) > 1
    UNION ALL
    SELECT DISTINCT observed.case_name, observed.sku, 'different quantity'
    FROM observed JOIN expected USING (sku)
    WHERE observed.quantity IS NOT expected.quantity
)
SELECT cases.name AS run,
       COALESCE(findings.sku, '—') AS sku,
       COALESCE(findings.problem, 'matches expected') AS result
FROM cases LEFT JOIN findings ON findings.case_name = cases.name
ORDER BY cases.name, findings.sku, findings.problem;
