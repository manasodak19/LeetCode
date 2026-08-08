# Write your MySQL query statement below
SELECT p.firstName,
       p.lastName,
       a.city,
       a.state
FROM Person p
left outer JOIN Address a
ON p.personId = a.personId;