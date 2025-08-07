folder -> Section 1 : - 

Query for -> create table,
             names of students who scored more than 85 in all subjects.
              find the average score of students in each department.
              . List students who were admitted in the last 6 months and have an average score greater than 80.

folder -> Section 2 : - 

Task 1 : Department Score Aggregation 
Task 2 : Filter High Scoring Students

main.py : - 
POST api for /average-score



Test In POSTMAN : - 
POST http://127.0.0.1:8000/average-score 

Header : Key -> Content-Type , Value -> application/json
Body : {
  "scores": [88, 92, 76, 81]
}


.env : - connect to db with mysql ( i used phpmyadmin ) 
