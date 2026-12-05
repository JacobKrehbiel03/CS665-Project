import kivy

from kivy.app import App
from kivy.app import Widget

from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput


from kivy.uix.screenmanager import ScreenManager, Screen



class WorkerCreateScreen(Screen):

    def try_create(self, test):

        #create the worker id, and then redirect
        test


    def __init__(self, **kwargs):
        super(WorkerCreateScreen, self).__init__(**kwargs)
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
        self.add_widget(layout)



class WorkerLoginScreen(Screen):

    def to_worker_page(self, test):
        #may have to create, based on username
        screen_worker = WorkerPage()
        self.parent.add_widget(screen_worker)
        self.parent.switch_to(screen_worker)

    def to_create_worker(self, test):
        screen_worker = WorkerCreateScreen()
        self.parent.switch_to(screen_worker)

    def __init__(self, **kwargs):
        super(WorkerLoginScreen, self).__init__(**kwargs)
        layout = GridLayout()
        layout.cols = 1
        layout.rows = 4
        layout.add_widget(Label(text = "Welcome to Worker Log In \nInput your worker id before and log in or create an account."))


        self.workerid = TextInput()
        layout.add_widget(self.workerid)

        button_to_workers = Button(text = "Log in")
        button_to_workers.bind(on_press = self.to_worker_page)
        layout.add_widget(button_to_workers)

        button_to_create = Button(text = "Create an account")
        button_to_create.bind(on_press = self.to_create_worker)
        layout.add_widget(button_to_create)
        self.add_widget(layout)


class LoginScreen(Screen):


    def to_worker_log_in(self,  test):
        screen_worker = WorkerLoginScreen()
        self.parent.add_widget(screen_worker)
        self.parent.switch_to(screen_worker)

    def to_company_log_in(self, test):
        screen_company = CompanyLoginScreen()
        self.parent.add_widget(screen_company)
        self.parent.switch_to(screen_company)
    
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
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
        sm = ScreenManager()

        screen1 = LoginScreen(name = "1")
        sm.add_widget(screen1)
        sm.switch_to(screen1)
        return sm

if __name__ == '__main__':
    MyApp().run()