-- still hadn't put anything in yet, need to swap out  worker_id for uuid
-- could do alter or something, but since still not made, just drop and replace

drop table ShiftWorkers;

Create Table ShiftWorkers(

    company_name VarChar(500) Not Null, 

    job_title VarChar(100) Not Null, 
 
    site VarChar(500) Not Null, 

    start_time TimeStamp Not Null,

    worker_id uuid Not Null, --Foreign Key to workers

    hours_worked Float,

    performance_rating Int,

    Constraint shift_id Foreign Key (company_name, job_title, site, start_time) References Shifts(company_name, job_title, site, start_time),

    Constraint shift_worker_id Primary Key (company_name, job_title, site, start_time, worker_id) 
);