--5 rooms with the smallest average age of students

SELECT 
    r.name, 
    ROUND(AVG(EXTRACT(YEAR FROM AGE(CURRENT_DATE, s.birthday)))::numeric, 2) as avg_age 
FROM rooms r 
JOIN students s ON r.id = s.room_id 
GROUP BY r.id, r.name 
ORDER BY avg_age ASC 
LIMIT 5;