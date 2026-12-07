
from kivy.uix.screenmanager import ScreenManager, Screen
from sqlalchemy import *

import Company
import Shift
from datetime import datetime
import time

from decimal import Decimal

from datetime import time as convert_time
from kivy.app import App
from kivy.app import Widget

from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

from kivy.uix.screenmanager import ScreenManager, Screen

class JobTypeScreen(Screen):

    def try_create(self, test):

        #create the worker id, and then redirect

        with self.engine.begin() as conn:
            jobtypes = Table("jobtypes", MetaData(), autoload_with = self.engine)
            update_com = update(jobtypes).where(jobtypes.c.company_name == self.company_name).where(jobtypes.c.job_title == self.title.text).values(
                   pay_rate = Decimal(self.pay_rate.text))
            conn.execute(update_com)

        jobtype_screen = JobTypeScreen(self.engine, self.company_name, self.title)
        self.parent.switch_to(jobtype_screen)


    def go_back(self, test):

        company_screen = Company.CompanyScreen(self.engine, self.company_name)
        self.parent.switch_to(company_screen)

    def shifts(self, test):
        shifts_screen = Shift.ShiftsScreen(self.engine, self.company_name, self.title.text)
        self.parent.switch_to(shifts_screen)

    def shift_create(self, test):
        shifts_screen = Shift.ShiftCreateScreen(self.engine, self.company_name, self.title.text)
        self.parent.switch_to(shifts_screen)


    def __init__(self, engine, name,title, **kwargs):
        super(JobTypeScreen, self).__init__(**kwargs)

        self.engine = engine
        with self.engine.begin() as conn:
            jobtypes = Table("jobtypes", MetaData(), autoload_with = self.engine)
            select_com = select(jobtypes).where(jobtypes.c.company_name == name).where(jobtypes.c.job_title == title)
            jobtype = conn.execute(select_com)
        jobtype = jobtype.first() #only get first
        layout = GridLayout()
        self.title = title
        self.company_name = name
        layout.cols = 2
        layout.rows = 5
        layout.add_widget(Label(text = "Create JobType available here"))

        layout.add_widget(Label(text = "Input Below"))

 
        layout.add_widget(Label(text = "Job Title (Cannot Change)"))


        self.title = Label(text = jobtype.job_title)
        layout.add_widget(self.title)


        layout.add_widget(Label(text = "Pay Rate Per Hour (No $)"))

        self.pay_rate = TextInput(text = str(jobtype.pay_rate))
        layout.add_widget(self.pay_rate)


        button_to_create = Button(text = "Edit JobType")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)


        button_to_shifts = Button(text = "View Shifts")
        button_to_shifts.bind(on_press = self.shifts)
        layout.add_widget(button_to_shifts)
        button_to_create_shift = Button(text = "Create Shift")
        button_to_create_shift.bind(on_press = self.shift_create)
        layout.add_widget(button_to_create_shift)


        self.add_widget(layout)
            
class JobTypesScreen(Screen):

    def go_back(self, test):

        company_screen = Company.CompanyScreen(self.engine, self.company_name)
        self.parent.switch_to(company_screen)



    def view_page(self, title):
        jobtype_screen = JobTypeScreen(self.engine, self.company_name, title)
        self.parent.switch_to(jobtype_screen)


    def __init__(self, engine, name, **kwargs):
        super(JobTypesScreen, self).__init__(**kwargs)
        self.engine = engine
        self.company_name = name
        with self.engine.begin() as conn:
            jobtypes = Table("jobtypes", MetaData(), autoload_with = self.engine)
            select_com = select(jobtypes).where(jobtypes.c.company_name == self.company_name).order_by(jobtypes.c.job_title)
            jobtypes = conn.execute(select_com)
        layout = GridLayout()

        layout.cols = 1
        layout.rows = jobtypes.rowcount + 2
    
        layout.add_widget(Label(text = "JobTypes (Click to View Page)"))


        for jobtype in jobtypes:
            button = Button(text = "Title :" + str(jobtype.job_title) + "\n" + 
                            "Pay Rate:" + str(jobtype.pay_rate))
            button.bind(on_press = lambda x,title = jobtype.job_title: self.view_page(title))
            layout.add_widget(button)

        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)

class JobTypeCreateScreen(Screen):

    def try_create(self, test):

        #create the worker id, and then redirect

        with self.engine.begin() as conn:
            jobtypes = Table("jobtypes", MetaData(), autoload_with = self.engine)
            insert_com = insert(jobtypes).values(
                company_name = self.company_name,
                  job_title = self.title.text, pay_rate = Decimal(self.pay_rate.text))
            conn.execute(insert_com)

        job_type_screen = JobTypeScreen(self.engine, self.company_name, self.title.text)
        self.parent.switch_to(job_type_screen)


    def go_back(self, test):

        company_screen = Company.CompanyScreen(self.engine, self.company_name)
        self.parent.switch_to(company_screen)



    def __init__(self, engine, name, **kwargs):
        super(JobTypeCreateScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        self.company_name = name
        layout.cols = 2
        layout.rows = 4
        layout.add_widget(Label(text = "Create JobType available here"))

        layout.add_widget(Label(text = "Input Below"))

        layout.add_widget(Label(text = "Job Title (Cannot Change After Creation)"))


        self.title = TextInput()
        layout.add_widget(self.title)


        layout.add_widget(Label(text = "Pay Rate Per Hour (No $)"))

        self.pay_rate = TextInput()
        layout.add_widget(self.pay_rate)

        button_to_create = Button(text = "Create JobType")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)