SELECT t.month, a.code AS airport, SUM(t.passengers) AS passengers,
 SUM(CASE WHEN t.segment='international' THEN t.passengers ELSE 0 END) AS international,
 SUM(CASE WHEN t.segment='domestic' THEN t.passengers ELSE 0 END) AS domestic,
 o.movements
FROM traffic t JOIN airports a ON t.airport_code=a.code
JOIN operations o ON o.airport_code=t.airport_code AND o.month=t.month
GROUP BY t.month,a.code,o.movements ORDER BY t.month;
