
from kivy.uix.screenmanager import ScreenManager, Screen
from sqlalchemy import *
import JobType
import ShiftWorker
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

class ShiftScreen(Screen):

    def try_create(self, test):


        with self.engine.begin() as conn:
            shifts = Table("shifts", MetaData(), autoload_with = self.engine)

            #really one one that can be updated fairly
            update_com = update(shifts).where(shifts.c.company_name == self.company_name).where(shifts.c.job_title == self.title).where(
                shifts.c.site == self.site.text).where(shifts.c.start_time == self.start_time_full).values(
                  people_required = int(self.people_required.text))
            conn.execute(update_com)

        shift_screen = ShiftScreen(self.engine, self.company_name, self.title, self.site.text, self.start_time_full)
        self.parent.switch_to(shift_screen)


    def go_back(self, test):
        jobtype_screen = JobType.JobTypeScreen(self.engine, self.company_name, self.title)
        self.parent.switch_to(jobtype_screen)

    def shift_workers(self, test):
        screen = ShiftWorker.ShiftWorkersFromShift(self.engine, self.company_name, self.title, self.site.text, self.start_time_full)
        self.parent.switch_to(screen)

    def __init__(self, engine, name, title, site, start_time, **kwargs):
        super(ShiftScreen, self).__init__(**kwargs)
        self.engine = engine
        with self.engine.begin() as conn:
            shifts = Table("shifts", MetaData(), autoload_with = self.engine)
            select_com = select(shifts).where(shifts.c.company_name == name).where(shifts.c.job_title == title).where(
                shifts.c.site == site).where(shifts.c.start_time == start_time)
            shift = conn.execute(select_com)
        shift = shift.first() #only get first
        layout = GridLayout()
        
        self.company_name = name
        self.title = title
        self.start_time_full = start_time
        layout.cols = 2
        layout.rows = 8
        layout.add_widget(Label(text = "View shift available here"))

        layout.add_widget(Label(text = "Input Below"))

        layout.add_widget(Label(text = "Job Site (cannot change)"))

        self.site = Label(text= shift.site)
        layout.add_widget(self.site)


        layout.add_widget(Label(text = "Date DD/MM/YYYY (Cannot Change)"))
        start_time = shift.start_time
        self.date = Label(text= str(start_time.date()))
        layout.add_widget(self.date)
        layout.add_widget(Label(text = "Start Time (Military) HH:MM (Cannot Change)"))

        self.start_time = Label(text = str(start_time.time()))
        layout.add_widget(self.start_time)


        layout.add_widget(Label(text = "End Time (Military) HH:MM (Cannot Change)"))

        self.end_time = Label(text= str(shift.end_time.time()))
        layout.add_widget(self.end_time)

        layout.add_widget(Label(text = "People Required (write number like 7)"))

        self.people_required = TextInput(text = str(shift.people_required))
        layout.add_widget(self.people_required)
    

        button_to_create = Button(text = "Edit Shift")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)

        button_to_shift_workers = Button(text = "View Shift Workers (and Edit Performance)")
        button_to_shift_workers.bind(on_press = self.shift_workers)
        layout.add_widget(button_to_shift_workers)

        self.add_widget(layout)

            
class ShiftsScreen(Screen):

    def go_back(self, test):

        jobtype_screen = JobType.JobTypeScreen(self.engine, self.company_name, self.title)
        self.parent.switch_to(jobtype_screen)



    def view_page(self, site, start_time_full):
        shift_screen = ShiftScreen(self.engine, self.company_name, self.title, site, start_time_full)
        self.parent.switch_to(shift_screen)


    def __init__(self, engine, name, title, **kwargs):
        super(ShiftsScreen, self).__init__(**kwargs)
        self.engine = engine
        self.company_name = name
        self.title = title
        with self.engine.begin() as conn:
            shifts = Table("shifts", MetaData(), autoload_with = self.engine)
            select_com = select(shifts).where(shifts.c.company_name == self.company_name).where(shifts.c.job_title == title).order_by(shifts.c.start_time)
            shifts = conn.execute(select_com)
        layout = GridLayout()

        layout.cols = 1
        layout.rows = shifts.rowcount + 2
    
        layout.add_widget(Label(text = "Shifts (Click to View Page)"))


        for shift in shifts:
            button = Button(text = "Site: " + str(shift.site) + "\n"
                            "Start Time:" + str(shift.start_time) + "-" + str(shift.end_time) + "\n"
                            "People Required:  " + str(shift.people_required))
            button.bind(on_press = lambda x, site = shift.site, start_time = shift.start_time: self.view_page(site, start_time))
            layout.add_widget(button)

        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)

class ShiftCreateScreen(Screen):

    def try_create(self, test):

        #create the worker id, and then redirect

        with self.engine.begin() as conn:
            shifts = Table("shifts", MetaData(), autoload_with = self.engine)
            date = datetime.strptime(self.date.text,"%d/%m/%Y").date()
            start_time = convert_time(int(self.start_time.text[0:2]), int(self.start_time.text[3:4]))
            start_time = datetime.combine(date, start_time)
            end_time = convert_time(int(self.end_time.text[0:2]), int(self.end_time.text[3:4]))
            end_time = datetime.combine(date, end_time)

            insert_com = insert(shifts).values(
                company_name = self.company_name, job_title = self.title, site = self.site.text, 
                   start_time = start_time, end_time = end_time, people_required = int(self.people_required.text))
            conn.execute(insert_com)

        shift_screen = ShiftScreen(self.engine, self.company_name, self.title, self.site.text, start_time)
        self.parent.switch_to(shift_screen)


    def go_back(self, test):

        jobtype_screen = JobType.JobTypeScreen(self.engine, self.company_name, self.title)
        self.parent.switch_to(jobtype_screen)



    def __init__(self, engine, name, title, **kwargs):
        super(ShiftCreateScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        self.company_name = name
        self.title = title
        layout.cols = 2
        layout.rows = 7
        layout.add_widget(Label(text = "Create shift available here"))

        layout.add_widget(Label(text = "Input Below"))

        layout.add_widget(Label(text = "Job Site"))

        self.site = TextInput(text= "")
        layout.add_widget(self.site)

        layout.add_widget(Label(text = "Date DD/MM/YYYY (Cannot Change)"))
        self.date = TextInput(text= "DD/MM/YYYY")
        layout.add_widget(self.date)
        layout.add_widget(Label(text = "Start Time (Military) HH:MM (Cannot Change)"))

        self.start_time = TextInput(text= "HH:MM")
        layout.add_widget(self.start_time)


        layout.add_widget(Label(text = "End Time (Military) HH:MM (Cannot Change)"))

        self.end_time = TextInput(text= "HH:MM")
        layout.add_widget(self.end_time)

        layout.add_widget(Label(text = "People Required (write number like 7)"))

        self.people_required = TextInput()
        layout.add_widget(self.people_required)

        button_to_create = Button(text = "Create Shift")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)