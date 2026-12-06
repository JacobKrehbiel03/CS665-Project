-- change to actual uuids where was using varchar before
-- Alter Table Workers
-- 	Alter worker_id  type uuid USING worker_id::uuid;

-- Alter Table WorkerSchedules
-- 	Alter schedule_id type uuid USING worker_id::uuid;\

-- At least, that was initial plan

-- will now just drop all and remake with correct type

-- shows how difficult this can be to change (though I'm sure theres a better way than this)
drop table Workers, WorkerSchedules, Companies, JobTypes, Shifts, ShiftWorkers;

Create Table Workers(

    worker_id UUID Primary Key Default uuidv7(),

    first_name VarChar(100),

    last_name VarChar(100),

    middle_name VarChar(100)
);

Create Table WorkerSchedules(
    schedule_id UUID Primary Key Default uuidv7(),

    worker_id UUID, --Foreign key to worker

    work_date Date,

    start_time Time,

    end_time Time,

    Foreign Key (worker_id) References workers(worker_id)
);

Create Table Companies(
    company_name VarChar(500) Primary Key,

    company_founded TimeStamp,

    --company_matches Int, Create with queries live instead

    company_revenue Decimal(32, 2)
);

Create Table JobTypes(
    company_name VarChar(500) Not Null, --Foreign Key to company

    job_title VarChar(100) Not Null, 
    --here will be where skills are listed, a column for each skill type where it is boolean true or false, along with other requirements like "Over 18 required, boolean")

    pay_rate Decimal(32, 2),

    Constraint job_id Primary Key (company_name, job_title),

    Foreign Key (company_name) References Companies(company_name)
);

Create Table Shifts( 
    company_name VarChar(500) Not Null, 

    job_title VarChar(100) Not Null, 
 
    site VarChar(500) Not Null, 

    start_time TimeStamp Not Null,

    end_time TimeStamp Not Null,

    people_required Int,

    --people_available Int, can be gotten from query

    Constraint shift_id Primary Key (company_name, job_title,  site, start_time),

    Foreign Key (company_name, job_title) References JobTypes(company_name, job_title)
);

Create Table ShiftWorkers(

    company_name VarChar(500) Not Null, 

    job_title VarChar(100) Not Null, 
 
    site VarChar(500) Not Null, 

    start_time TimeStamp Not Null,

    worker_id VarChar(10) Not Null, --Foreign Key to workers

    hours_worked Float,

    performance_rating Int,

    Constraint shift_id Foreign Key (company_name, job_title, site, start_time) References Shifts(company_name, job_title, site, start_time),

    Constraint shift_worker_id Primary Key (company_name, job_title, site, start_time, worker_id) 
);
