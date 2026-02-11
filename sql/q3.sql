--5 rooms with the largest difference in the age of students

SELECT 
    r.name, 
    EXTRACT(YEAR FROM AGE(MIN(s.birthday), MAX(s.birthday))) as age_diff
FROM rooms r 
JOIN students s ON r.id = s.room_id 
GROUP BY r.id, r.name 
ORDER BY age_diff DESC 
LIMIT 5;