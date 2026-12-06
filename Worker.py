
from kivy.uix.screenmanager import ScreenManager, Screen
from sqlalchemy import *
import Schedule
import Main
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


class WorkerScreen(Screen):

    def try_edit(self, test):

        #create the worker id, and then redirect

        with self.engine.begin() as conn:
            workers = Table("workers", MetaData(), autoload_with = self.engine)
            update_com = update(workers).where(workers.c.worker_id==self.id).values(first_name = self.firstname.text, middle_name = self.middlename.text, last_name = self.lastname.text)
            conn.execute(update_com)

        worker_screen = WorkerScreen(self.engine, self.firstname.text)
        self.parent.switch_to(worker_screen)

      
    def go_back(self, test):

        worker_screen = Main.WorkerLoginScreen(self.engine)
        self.parent.switch_to(worker_screen)

    def schedules(self, test):
        schedules_screen = Schedule.SchedulesScreen(self.engine, self.id, self.worker_name)
        self.parent.switch_to(schedules_screen)

    def schedule_create(self, test):
        schedules_screen = Schedule.ScheduleCreateScreen(self.engine, self.id, self.worker_name)
        self.parent.switch_to(schedules_screen)

    def potential_shifts(self, test):
        shifts_screen = ShiftWorker.WorkerShiftsAvailable(self.engine, self.id, self.worker_name)
        self.parent.switch_to(shifts_screen)

    def accepted_shifts(self, test):
        shifts_screen = ShiftWorker.WorkerShiftsAccepted(self.engine, self.id, self.worker_name)
        self.parent.switch_to(shifts_screen)

    #note I understand, would make more sense to have username, but just doing this for now, for simplicity sake
    def __init__(self, engine, name, **kwargs):
        super(WorkerScreen, self).__init__(**kwargs)
        self.engine = engine

        with self.engine.begin() as conn:
            workers = Table("workers", MetaData(), autoload_with = self.engine)
            select_com = select(workers).where(workers.c.first_name == name)
            worker = conn.execute(select_com)
        worker = worker.first() #only get first
        self.id = worker.worker_id
        self.worker_name = worker.first_name
        layout = GridLayout()
        layout.cols = 2
        layout.rows = 7
        layout.add_widget(Label(text = "Welcome"))

        layout.add_widget(Label(text = "Features"))

        layout.add_widget(Label(text = "First Name"))


        self.firstname = TextInput(text = worker.first_name)
        layout.add_widget(self.firstname)


        layout.add_widget(Label(text = "Middle Name"))

        self.middlename = TextInput(text = worker.middle_name)
        layout.add_widget(self.middlename)


        layout.add_widget(Label(text = "Last Name"))

        self.lastname = TextInput(text = worker.last_name)
        layout.add_widget(self.lastname)

 

        button_to_create = Button(text = "Edit account")
        button_to_create.bind(on_press = self.try_edit)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)


        button_to_schedules = Button(text = "View Schedules")
        button_to_schedules.bind(on_press = self.schedules)
        layout.add_widget(button_to_schedules)
        button_to_create_schedule = Button(text = "Create Schedule")
        button_to_create_schedule.bind(on_press = self.schedule_create)
        layout.add_widget(button_to_create_schedule)

        button_to_accepted_shifts = Button(text = "View Accepted Shifts")
        button_to_accepted_shifts.bind(on_press = self.accepted_shifts)
        layout.add_widget(button_to_accepted_shifts)
        button_to_potential_shifts = Button(text = "View Potential Shifts (Sign Up?)")
        button_to_potential_shifts.bind(on_press = self.potential_shifts)
        layout.add_widget(button_to_potential_shifts)
        self.add_widget(layout)
        


class WorkerCreateScreen(Screen):


    def try_create(self, test):

        #create the worker id, and then redirect

        with self.engine.begin() as conn:
            workers = Table("workers", MetaData(), autoload_with = self.engine)
            insert_com = insert(workers).values(first_name = self.firstname.text, middle_name = self.middlename.text, last_name = self.lastname.text)
            conn.execute(insert_com)

        worker_screen = WorkerScreen(self.engine, self.firstname.text)
        self.parent.switch_to(worker_screen)


    def go_back(self, test):

        worker_screen = Main.WorkerLoginScreen(self.engine)
        self.parent.switch_to(worker_screen)



    def __init__(self, engine, **kwargs):
        super(WorkerCreateScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        layout.cols = 2
        layout.rows = 5
        layout.add_widget(Label(text = "Create an account here"))

        layout.add_widget(Label(text = "Input Below"))

        layout.add_widget(Label(text = "First Name"))


        self.firstname = TextInput()
        layout.add_widget(self.firstname)


        layout.add_widget(Label(text = "Middle Name"))

        self.middlename = TextInput()
        layout.add_widget(self.middlename)


        layout.add_widget(Label(text = "Last Name"))

        self.lastname = TextInput()
        layout.add_widget(self.lastname)

 

        button_to_create = Button(text = "Create account")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)


        
        

