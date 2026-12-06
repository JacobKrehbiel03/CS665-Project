
from kivy.uix.screenmanager import ScreenManager, Screen
from sqlalchemy import *
import Worker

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

class ScheduleScreen(Screen):

    def try_create(self, test):

        #create the worker id, and then redirect

        with self.engine.begin() as conn:
            schedules = Table("workerschedules", MetaData(), autoload_with = self.engine)
            date = datetime.strptime(self.date.text,"%d/%m/%Y").date()
            start_time = convert_time(int(self.start_time.text[0:2]), int(self.start_time.text[3:4]))
            end_time = convert_time(int(self.end_time.text[0:2]), int(self.end_time.text[3:4]))
            update_com = update(schedules).where(schedules.c.schedule_id == self.s_id).values(
                worker_id = self.w_id,
                  work_date = date, start_time = start_time, end_time = end_time)
            conn.execute(update_com)

        schedule_screen = ScheduleScreen(self.engine, self.s_id, self.worker_name)
        self.parent.switch_to(schedule_screen)


    def go_back(self, test):

        worker_screen = Worker.WorkerScreen(self.engine, self.worker_name)
        self.parent.switch_to(worker_screen)



    def __init__(self, engine, s_id,name, **kwargs):
        super(ScheduleScreen, self).__init__(**kwargs)
        self.engine = engine
        with self.engine.begin() as conn:
            schedules = Table("workerschedules", MetaData(), autoload_with = self.engine)
            select_com = select(schedules).where(schedules.c.schedule_id == s_id)
            schedule = conn.execute(select_com)
        schedule = schedule.first() #only get first
        layout = GridLayout()
        self.s_id = s_id
        self.worker_name = name
        layout.cols = 2
        layout.rows = 5
        layout.add_widget(Label(text = "Create schedule available here"))

        layout.add_widget(Label(text = "Input Below"))

        layout.add_widget(Label(text = "Date DD/MM/YYYY"))


        self.date = TextInput(text= str(schedule.work_date))
        layout.add_widget(self.date)


        layout.add_widget(Label(text = "Start Time Available (Military) HH:MM"))

        self.start_time = TextInput(text= str(schedule.start_time))
        layout.add_widget(self.start_time)


        layout.add_widget(Label(text = "End Time Available (Military) HH:MM"))

        self.end_time = TextInput(text= str(schedule.end_time))
        layout.add_widget(self.end_time)

    

        button_to_create = Button(text = "Edit Schedule")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)
            
class SchedulesScreen(Screen):

    def go_back(self, test):

        worker_screen = Worker.WorkerScreen(self.engine, self.worker_name)
        self.parent.switch_to(worker_screen)



    def view_page(self, s_id):
        schedule_screen = ScheduleScreen(self.engine, s_id, self.worker_name)
        self.parent.switch_to(schedule_screen)


    def __init__(self, engine, w_id,name, **kwargs):
        super(SchedulesScreen, self).__init__(**kwargs)
        self.engine = engine
        self.w_id = w_id
        self.worker_name = name
        with self.engine.begin() as conn:
            schedules = Table("workerschedules", MetaData(), autoload_with = self.engine)
            select_com = select(schedules).where(schedules.c.worker_id == w_id).order_by(schedules.c.work_date)
            schedules = conn.execute(select_com)
        layout = GridLayout()

        layout.cols = 1
        layout.rows = schedules.rowcount + 2
    
        layout.add_widget(Label(text = "Schedules (Click to View Page)"))


        for schedule in schedules:
            button = Button(text = "Date :" + str(schedule.work_date) + "\n" + 
                            "Time:" + str(schedule.start_time) + " - " + str(schedule.end_time))
            button.bind(on_press = lambda x, schedule_id = schedule.schedule_id: self.view_page(schedule_id))
            layout.add_widget(button)

        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)

class ScheduleCreateScreen(Screen):

    def try_create(self, test):

        #create the worker id, and then redirect

        with self.engine.begin() as conn:
            schedules = Table("workerschedules", MetaData(), autoload_with = self.engine)
            date = datetime.strptime(self.date.text,"%d/%m/%Y").date()
            start_time = convert_time(int(self.start_time.text[0:2]), int(self.start_time.text[3:4]))
            end_time = convert_time(int(self.end_time.text[0:2]), int(self.end_time.text[3:4]))
            insert_com = insert(schedules).values(
                worker_id = self.w_id,
                  work_date = date, start_time = start_time, end_time = end_time)
            conn.execute(insert_com)

        worker_screen = Worker.WorkerScreen(self.engine, self.worker_name)
        self.parent.switch_to(worker_screen)


    def go_back(self, test):

        worker_screen = Worker.WorkerScreen(self.engine, self.worker_name)
        self.parent.switch_to(worker_screen)



    def __init__(self, engine, w_id,name, **kwargs):
        super(ScheduleCreateScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        self.w_id = w_id
        self.worker_name = name
        layout.cols = 2
        layout.rows = 5
        layout.add_widget(Label(text = "Create schedule available here"))

        layout.add_widget(Label(text = "Input Below"))

        layout.add_widget(Label(text = "Date DD/MM/YYYY"))


        self.date = TextInput(text= "DD/MM/YYYY")
        layout.add_widget(self.date)


        layout.add_widget(Label(text = "Start Time Available (Military) HH:MM"))

        self.start_time = TextInput(text= "HH:MM")
        layout.add_widget(self.start_time)


        layout.add_widget(Label(text = "End Time Available (Military) HH:MM"))

        self.end_time = TextInput(text= "HH:MM")
        layout.add_widget(self.end_time)

    

        button_to_create = Button(text = "Create Schedule")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)