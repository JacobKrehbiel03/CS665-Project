import kivy
from sqlalchemy import *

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

        worker_screen = WorkerLoginScreen(self.engine)
        self.parent.switch_to(worker_screen)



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
        layout = GridLayout()
        layout.cols = 2
        layout.rows = 5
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

        worker_screen = WorkerLoginScreen(self.engine)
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
        


class WorkerLoginScreen(Screen):

    def to_worker_page(self, test):
        #may have to create, based on username
        screen_worker = WorkerScreen(self.engine, self.workername.text)
        self.parent.switch_to(screen_worker)

    def to_create_worker(self, test):
        screen_worker = WorkerCreateScreen(self.engine)
        self.parent.switch_to(screen_worker)

    def __init__(self, engine, **kwargs):
        super(WorkerLoginScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        layout.cols = 1
        layout.rows = 4
        layout.add_widget(Label(text = "Welcome to Worker Log In \nInput your worker name before and log in or create an account."))


        self.workername = TextInput()
        layout.add_widget(self.workername)

        button_to_workers = Button(text = "Log in")
        button_to_workers.bind(on_press = self.to_worker_page)
        layout.add_widget(button_to_workers)

        button_to_create = Button(text = "Create an account")
        button_to_create.bind(on_press = self.to_create_worker)
        layout.add_widget(button_to_create)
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
        db_url = "postgresql+psycopg://postgres:data@localhost:5433/postgres"
        engine = create_engine(db_url)

        sm = ScreenManager()

   
        worker_schedules = Table("workerschedules", MetaData(), autoload_with = engine)
        screen1 = LoginScreen(engine, name = "1")
        sm.add_widget(screen1)
        sm.switch_to(screen1)
        return sm

if __name__ == '__main__':
    MyApp().run()