--List of rooms and the number of students in each of them

SELECT r.name, COUNT(s.id) 
FROM rooms r 
LEFT JOIN students s 
ON r.id = s.room_id 
GROUP BY r.id, r.name