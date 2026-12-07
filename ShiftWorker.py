
from kivy.uix.screenmanager import ScreenManager, Screen
from sqlalchemy import *
import Worker
import Shift

from datetime import datetime
import time
from datetime import time as convert_time
from kivy.app import App
from kivy.app import Widget

from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

from kivy.uix.screenmanager import ScreenManager, Screen


class ShiftWorkerScreen(Screen):
    def try_create(self, test):


        with self.engine.begin() as conn:
            shiftworkers = Table("shiftworkers", MetaData(), autoload_with = self.engine)

            #really one one that can be updated fairly
            update_com = update(shiftworkers).where(shiftworkers.c.company_name == self.company_name,
                                                    shiftworkers.c.job_title == self.job_title,
                                                    shiftworkers.c.site == self.site,
                                                    shiftworkers.c.start_time == self.start_time,
                                                    shiftworkers.c.worker_id == self.worker_id).values(
                                                    hours_worked = float(self.hours_worked.text), performance_rating = int(self.performance_rating.text))
            conn.execute(update_com)

        shiftworker_screen = ShiftWorkerScreen(self.engine, self.company_name, self.job_title, self.site, self.start_time, self.worker_id)
        self.parent.switch_to(shiftworker_screen)


    def go_back(self, test):

        jobtype_screen = ShiftWorkersFromShift(self.engine, self.company_name, self.job_title, self.site, self.start_time)
        self.parent.switch_to(jobtype_screen)



    def __init__(self, engine, company_name, job_title, site, start_time, worker_id, **kwargs):
        super(ShiftWorkerScreen, self).__init__(**kwargs)
        self.engine = engine
        self.company_name = company_name
        self.job_title = job_title
        self.site = site
        self.start_time = start_time
        self.worker_id = worker_id
        with self.engine.begin() as conn:
        
            shiftworkers = Table("shiftworkers", MetaData(), autoload_with = self.engine)
            select_com = select(shiftworkers).where(shiftworkers.c.company_name == company_name,
                                                    shiftworkers.c.job_title == job_title,
                                                    shiftworkers.c.site == site,
                                                    shiftworkers.c.start_time == start_time,
                                                    shiftworkers.c.worker_id == worker_id) 
            select_com = select_com.order_by(shiftworkers.c.start_time)
            
            shiftworkers = conn.execute(select_com)
        shiftworker = shiftworkers.first() #only get first
        layout = GridLayout()
        layout.cols = 2
        layout.rows = 7
        layout.add_widget(Label(text = "Edit Performance"))

        layout.add_widget(Label(text = "Input Below"))
    
        layout.add_widget(Label(text = "Hours Worked (Just Write The Number, can be decimal)"))

        self.hours_worked = TextInput(text = str(shiftworker.hours_worked))
        layout.add_widget(self.hours_worked)
    
        layout.add_widget(Label(text = "Performance Rating (Integer 1-5)"))

        self.performance_rating = TextInput(text = str(shiftworker.performance_rating))
        layout.add_widget(self.performance_rating)

        button_to_create = Button(text = "Edit ShiftWorker Performance")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)

class ShiftWorkersFromShift(Screen):

    def edit_performance(self, worker_id):
        

        screen = ShiftWorkerScreen(self.engine, self.company_name, self.job_title, self.site, self.start_time, worker_id)
        self.parent.switch_to(screen)


    def go_back(self, test):

        shift_screen = Shift.ShiftScreen(self.engine, self.company_name, self.job_title, self.site, self.start_time)
        self.parent.switch_to(shift_screen)



    def __init__(self, engine, company_name, job_title, site, start_time, **kwargs):
        super(ShiftWorkersFromShift, self).__init__(**kwargs)
        self.engine = engine

        #one of the more complex SQL commands for entire project
        layout = GridLayout()
        self.company_name = company_name
        self.job_title = job_title
        self.site = site
        self.start_time = start_time
        with self.engine.begin() as conn:
            
            shiftworkers = Table("shiftworkers", MetaData(), autoload_with = self.engine)
            workers = Table("workers", MetaData(), autoload_with = self.engine)
            select_com = select(shiftworkers,workers).where(shiftworkers.c.company_name == company_name,
                                                     shiftworkers.c.job_title == job_title,
                                                     shiftworkers.c.site == site,
                                                     shiftworkers.c.start_time == start_time)
            #join on workers, so we can get the worker name
            select_com = select_com.join(workers, workers.c.worker_id == shiftworkers.c.worker_id)
            select_com = select_com.order_by(shiftworkers.c.start_time)
            
            shiftworkers = conn.execute(select_com)
        layout = GridLayout()

        layout.cols = 1
        layout.rows = shiftworkers.rowcount + 2
    
        layout.add_widget(Label(text = "Shift Workers (Click to Add/Edit Performance)"))


        for shiftworker in shiftworkers:
            button = Button(text = "Worker: " + str(shiftworker.first_name) + "" + shiftworker.middle_name + " " + shiftworker.last_name)
            button.bind(on_press = lambda x, worker_id = shiftworker.worker_id: self.edit_performance(worker_id))
            layout.add_widget(button)

        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)


#first page should be worker looking at available shifts

class WorkerShiftsAccepted(Screen):

    # def accept_job(self, c_name, title, site, start_time):
    #     #stay on screen, but with job gone, and accept the job
    # #     with self.engine.begin() as conn:
    # #         shiftworkers = Table("shiftworkers", MetaData(), autoload_with = self.engine)
    # #         insert_com = insert(shiftworkers).values(
    # #             company_name = c_name, job_title = title, site = site, 
    # #                start_time = start_time, worker_id = self.worker_id)
    # #         conn.execute(insert_com)            

    #     screen = WorkerShiftsAvailable(self.engine, self.worker_id, self.worker_name)
    #     self.parent.switch_to(screen)
    def go_back(self, test):

        worker_screen = Worker.WorkerScreen(self.engine, self.worker_name)
        self.parent.switch_to(worker_screen)



    def __init__(self, engine, worker_id, worker_name, **kwargs):
        super(WorkerShiftsAccepted, self).__init__(**kwargs)
        self.engine = engine

        #one of the more complex SQL commands for entire project
        layout = GridLayout()
        self.worker_name = worker_name
        self.worker_id = worker_id
        with self.engine.begin() as conn:
            #get the schedules for the worker, then get all the shifts that the schedules allow for
            #note probably would be better if schedules/shifts shared format for date/time, as schedules has date and start + end, while date is part of start/end in shift
            schedules = Table("workerschedules", MetaData(), autoload_with = self.engine)
            # schedules_comm = select((schedules.c.work_date + schedules.c.start_time).label("start_time"),
            #                         (schedules.c.work_date + schedules.c.end_time).label("end_time")).where(schedules.c.worker_id == self.worker_id)
            # schedules_filtered_mut = conn.execute(schedules_comm)
            # schedules_filtered_mut = schedules_filtered_mut.fetchall()

            # schedules_start =  [row.start_time for row in schedules_filtered_mut]
            # schedules_end =  [row.end_time for row in schedules_filtered_mut]
            schedules_start = schedules.c.work_date + schedules.c.start_time
            schedules_end = schedules.c.work_date + schedules.c.end_time

            shifts = Table("shifts", MetaData(), autoload_with = self.engine)
            #it seems that we have to do shift start between start/end AND shift end between start/end, and it has to be done within an or for each start/end
            #asterisk before and, because we are splitting based on the zip on each or, not for each and
            select_com = select(shifts).where(*(or_(and_(schedules.c.worker_id == self.worker_id,shifts.c.start_time.between(schedules_start, schedules_end),
                                                       shifts.c.end_time.between(schedules_start, schedules_end)))))
            # select_com = select(shifts).where(or_(*(and_(shifts.c.start_time.between(schedule_start, schedule_end),
            #                                                        shifts.c.end_time.between(schedule_start, schedule_end)) for schedule_start, schedule_end in zip(schedules_start, schedules_end))))
            #also filter on not already having job
            shiftworkers = Table("shiftworkers", MetaData(), autoload_with = self.engine)
            select_com = select_com.outerjoin(shiftworkers, and_(shifts.c.company_name == shiftworkers.c.company_name,
                                                            shifts.c.job_title == shiftworkers.c.job_title,
                                                            shifts.c.site == shiftworkers.c.site,                                               
                                                            shifts.c.start_time == shiftworkers.c.start_time)).where(
                                                                shiftworkers.c.worker_id == self.worker_id)
                                         
            select_com = select_com.order_by(shifts.c.start_time)
            
            shifts = conn.execute(select_com)
        layout = GridLayout()

        layout.cols = 1
        layout.rows = shifts.rowcount + 2
    
        layout.add_widget(Label(text = "Shifts (Already Signed Up)"))


        for shift in shifts:
            button = Button(text = "Company: " + str(shift.company_name) + "\n" + 
                            "Job/Title: " + str(shift.job_title) + "\n" +
                            "Site: " + str(shift.site) + "\n" +
                            "Start Time:" + str(shift.start_time) + "-" + str(shift.end_time) + "\n" +
                            "People Required:  " + str(shift.people_required))
            # button.bind(on_press = lambda x, c_name = shift.company_name, title = shift.job_title,
            #             site = shift.site, start_time = shift.start_time: self.accept_job(c_name, title, site, start_time))
            layout.add_widget(button)

        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)



class WorkerShiftsAvailable(Screen):



    def accept_job(self, c_name, title, site, start_time):
        #stay on screen, but with job gone, and accept the job
        with self.engine.begin() as conn:
            shiftworkers = Table("shiftworkers", MetaData(), autoload_with = self.engine)
            insert_com = insert(shiftworkers).values(
                company_name = c_name, job_title = title, site = site, 
                   start_time = start_time, worker_id = self.worker_id)
            conn.execute(insert_com)            

        screen = WorkerShiftsAvailable(self.engine, self.worker_id, self.worker_name)
        self.parent.switch_to(screen)
    def go_back(self, test):

        worker_screen = Worker.WorkerScreen(self.engine, self.worker_name)
        self.parent.switch_to(worker_screen)



    def __init__(self, engine, worker_id, worker_name, **kwargs):
        super(WorkerShiftsAvailable, self).__init__(**kwargs)
        self.engine = engine

        #one of the more complex SQL commands for entire project
        layout = GridLayout()
        self.worker_name = worker_name
        self.worker_id = worker_id
        with self.engine.begin() as conn:
            #get the schedules for the worker, then get all the shifts that the schedules allow for
            #note probably would be better if schedules/shifts shared format for date/time, as schedules has date and start + end, while date is part of start/end in shift
            schedules = Table("workerschedules", MetaData(), autoload_with = self.engine)
            # schedules_comm = select((schedules.c.work_date + schedules.c.start_time).label("start_time"),
            #                         (schedules.c.work_date + schedules.c.end_time).label("end_time")).where(schedules.c.worker_id == self.worker_id)
            # schedules_filtered_mut = conn.execute(schedules_comm)
            # schedules_filtered_mut = schedules_filtered_mut.fetchall()

            # schedules_start =  [row.start_time for row in schedules_filtered_mut]
            # schedules_end =  [row.end_time for row in schedules_filtered_mut]
            schedules_start = schedules.c.work_date + schedules.c.start_time
            schedules_end = schedules.c.work_date + schedules.c.end_time

            shifts = Table("shifts", MetaData(), autoload_with = self.engine)
            #it seems that we have to do shift start between start/end AND shift end between start/end, and it has to be done within an or for each start/end
            #asterisk before and, because we are splitting based on the zip on each or, not for each and
            select_com = select(shifts).where(*(or_(and_(schedules.c.worker_id == self.worker_id,shifts.c.start_time.between(schedules_start, schedules_end),
                                                       shifts.c.end_time.between(schedules_start, schedules_end)))))
            # select_com = select(shifts).where(or_(*(and_(shifts.c.start_time.between(schedule_start, schedule_end),
            #                                                        shifts.c.end_time.between(schedule_start, schedule_end)) for schedule_start, schedule_end in zip(schedules_start, schedules_end))))
            #also filter on not already having job
            shiftworkers = Table("shiftworkers", MetaData(), autoload_with = self.engine)
            select_com = select_com.outerjoin(shiftworkers, and_(shifts.c.company_name == shiftworkers.c.company_name,
                                                            shifts.c.job_title == shiftworkers.c.job_title,
                                                            shifts.c.site == shiftworkers.c.site,                                               
                                                            shifts.c.start_time == shiftworkers.c.start_time)).where(
                                                                or_(shiftworkers.c.worker_id != self.worker_id,shiftworkers.c.worker_id.is_(None)))
                                         
            select_com = select_com.order_by(shifts.c.start_time)
            
            shifts = conn.execute(select_com)
        layout = GridLayout()

        layout.cols = 1
        layout.rows = shifts.rowcount + 2
    
        layout.add_widget(Label(text = "Shifts (Click to Sign Up)"))


        for shift in shifts:
            button = Button(text = "Company: " + str(shift.company_name) + "\n" + 
                            "Job/Title: " + str(shift.job_title) + "\n" +
                            "Site: " + str(shift.site) + "\n" +
                            "Start Time:" + str(shift.start_time) + "-" + str(shift.end_time) + "\n" +
                            "People Required:  " + str(shift.people_required))
            button.bind(on_press = lambda x, c_name = shift.company_name, title = shift.job_title,
                        site = shift.site, start_time = shift.start_time: self.accept_job(c_name, title, site, start_time))
            layout.add_widget(button)

        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)

       
