import kivy
from Worker import *
import Worker
import Company
from Schedule import *
from Company import *
from sqlalchemy import *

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

class CompanyLoginScreen(Screen):

    def to_company_page(self, test):
        #may have to create, based on username
        screen_company = Company.CompanyScreen(self.engine, self.company_name.text)
        self.parent.switch_to(screen_company)

    def to_create_company(self, test):
        screen_company = Company.CompanyCreateScreen(self.engine)
        self.parent.switch_to(screen_company)

    def go_back(self, test):

        screen_log_in = LoginScreen(self.engine)
        self.parent.switch_to(screen_log_in)

    def __init__(self, engine, **kwargs):
        super(CompanyLoginScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        layout.cols = 1
        layout.rows = 5
        layout.add_widget(Label(text = "Welcome to Company Log In \nInput your company name before and log in or create an account."))


        self.company_name = TextInput()
        layout.add_widget(self.company_name)

        button_to_companies = Button(text = "Log in")
        button_to_companies.bind(on_press = self.to_company_page)
        layout.add_widget(button_to_companies)

        button_to_create = Button(text = "Create a company account")
        button_to_create.bind(on_press = self.to_create_company)
        layout.add_widget(button_to_create)

        button_back = Button(text = "Back to Main Screen")
        button_back.bind(on_press = self.go_back)
        layout.add_widget(button_back)
        self.add_widget(layout)

                

class WorkerLoginScreen(Screen):

    def to_worker_page(self, test):
        #may have to create, based on username
        screen_worker = Worker.WorkerScreen(self.engine, self.workername.text)
        self.parent.switch_to(screen_worker)

    def to_create_worker(self, test):
        screen_worker = Worker.WorkerCreateScreen(self.engine)
        self.parent.switch_to(screen_worker)

    def go_back(self, test):

        screen_log_in = LoginScreen(self.engine)
        self.parent.switch_to(screen_log_in)
    def __init__(self, engine, **kwargs):
        super(WorkerLoginScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        layout.cols = 1
        layout.rows = 5
        layout.add_widget(Label(text = "Welcome to Worker Log In \nInput your worker name before and log in or create an account."))


        self.workername = TextInput()
        layout.add_widget(self.workername)

        button_to_workers = Button(text = "Log in")
        button_to_workers.bind(on_press = self.to_worker_page)
        layout.add_widget(button_to_workers)

        button_to_create = Button(text = "Create an account")
        button_to_create.bind(on_press = self.to_create_worker)
        layout.add_widget(button_to_create)

        button_back = Button(text = "Back to Main Screen")
        button_back.bind(on_press = self.go_back)
        layout.add_widget(button_back)
        self.add_widget(layout)


class LoginScreen(Screen):


    def to_worker_log_in(self,  test):
        screen_worker = WorkerLoginScreen(self.engine)
        self.parent.switch_to(screen_worker)

    def to_company_log_in(self, test):
        screen_company = CompanyLoginScreen(self.engine)
        self.parent.switch_to(screen_company)
    
    def __init__(self, engine, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        layout.cols = 1
        layout.rows = 3
        layout.add_widget(Label(text = "Welcome to WConnect"))
        button_to_workers = Button(text = "Log in as Worker")
        button_to_workers.bind(on_press = self.to_worker_log_in)
        layout.add_widget(button_to_workers)

        button_to_company = Button(text = "Log in as Company")
        button_to_company.bind(on_press = self.to_company_log_in)
        layout.add_widget(button_to_company)
        self.add_widget(layout)



    
class MyApp(App):

    def build(self):
        db_url = "postgresql+pg8000://postgres:data@localhost:5433/postgres"
        engine = create_engine(db_url)

        sm = ScreenManager()

   
        worker_schedules = Table("workerschedules", MetaData(), autoload_with = engine)
        screen1 = LoginScreen(engine, name = "1")
        sm.add_widget(screen1)
        sm.switch_to(screen1)
        return sm

if __name__ == '__main__':
    MyApp().run()