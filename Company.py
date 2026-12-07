from kivy.uix.screenmanager import ScreenManager, Screen
from sqlalchemy import *
from Main import *

import JobType

from datetime import datetime
import time
import Main
from datetime import time as convert_time
from kivy.app import App
from kivy.app import Widget

from decimal import Decimal

from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput



from kivy.uix.screenmanager import ScreenManager, Screen


class CompanyScreen(Screen):

    def try_edit(self, test):

        #create the company id, and then redirect

        with self.engine.begin() as conn:
            companies = Table("companies", MetaData(), autoload_with = self.engine)
            date = datetime.strptime(self.company_founded.text,"%d/%m/%Y").date()
            update_com = update(companies).where(companies.c.company_name == self.company_name.text).values(company_name = self.company_name.text,
                                                   company_founded = date, 
                                                   company_revenue = Decimal(self.company_revenue.text))
            conn.execute(update_com)

        company_screen = CompanyScreen(self.engine, self.company_name.text)
        self.parent.switch_to(company_screen)

      
    def go_back(self, test):

        company_screen = Main.CompanyLoginScreen(self.engine)
        self.parent.switch_to(company_screen)


    def job_types(self, test):
        job_types_screen = JobType.JobTypesScreen(self.engine, self.company_name.text)
        self.parent.switch_to(job_types_screen)

    def job_type_create(self, test):
        job_types_screen = JobType.JobTypeCreateScreen(self.engine, self.company_name.text)
        self.parent.switch_to(job_types_screen)


    #note I understand, would make more sense to have username, but just doing this for now, for simplicity sake
    def __init__(self, engine, name, **kwargs):
        super(CompanyScreen, self).__init__(**kwargs)
        self.engine = engine

        with self.engine.begin() as conn:
            companies = Table("companies", MetaData(), autoload_with = self.engine)
            select_com = select(companies).where(companies.c.company_name == name)
            company = conn.execute(select_com)
        company = company.first() #only get first
        self.company_name = company.company_name
        layout = GridLayout()
        layout.cols = 2
        layout.rows = 6
        layout.add_widget(Label(text = "Welcome"))

        layout.add_widget(Label(text = "Features"))

        layout.add_widget(Label(text = "Company Name"))


        self.company_name = TextInput(text = company.company_name)
        layout.add_widget(self.company_name)


        layout.add_widget(Label(text = "Company Founded DD/MM/YYYY"))

        self.company_founded = TextInput(text = str(company.company_founded))
        layout.add_widget(self.company_founded)

        layout.add_widget(Label(text = "Company Revenue (no $)"))
        self.company_revenue = TextInput(text = str(company.company_revenue))
        layout.add_widget(self.company_revenue)

 

        button_to_create = Button(text = "Edit account")
        button_to_create.bind(on_press = self.try_edit)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)


        button_to_job_types = Button(text = "View Job Types")
        button_to_job_types.bind(on_press = self.job_types)
        layout.add_widget(button_to_job_types)
        button_to_create_job_types = Button(text = "Create Job Type")
        button_to_create_job_types.bind(on_press = self.job_type_create)
        layout.add_widget(button_to_create_job_types)
        self.add_widget(layout)
        


class CompanyCreateScreen(Screen):


    def try_create(self, test):

        #create the company id, and then redirect

        with self.engine.begin() as conn:
            companies = Table("companies", MetaData(), autoload_with = self.engine)
            date = datetime.strptime(self.company_founded.text,"%d/%m/%Y").date()
            insert_com = insert(companies).values(company_name = self.company_name.text,
                                                   company_founded = date, 
                                                   company_revenue = Decimal(self.company_revenue.text))
            conn.execute(insert_com)

        company_screen = CompanyScreen(self.engine, self.company_name.text)
        self.parent.switch_to(company_screen)


    def go_back(self, test):

        company_screen = Main.CompanyLoginScreen(self.engine)
        self.parent.switch_to(company_screen)



    def __init__(self, engine, **kwargs):
        super(CompanyCreateScreen, self).__init__(**kwargs)
        self.engine = engine
        layout = GridLayout()
        layout.cols = 2
        layout.rows = 5
        layout.add_widget(Label(text = "Create an account here"))

        layout.add_widget(Label(text = "Input Below"))

        layout.add_widget(Label(text = "Company Name"))

        self.company_name = TextInput()
        layout.add_widget(self.company_name)


        layout.add_widget(Label(text = "Company Founded DD/MM/YYYY"))

        self.company_founded = TextInput(text = "DD/MM/YYYY")
        layout.add_widget(self.company_founded)

        layout.add_widget(Label(text = "Company Revenue (no $)"))
        self.company_revenue = TextInput()
        layout.add_widget(self.company_revenue)

 

        button_to_create = Button(text = "Create account")
        button_to_create.bind(on_press = self.try_create)
        layout.add_widget(button_to_create)
        button_to_back = Button(text = "Go Back")
        button_to_back.bind(on_press = self.go_back)
        layout.add_widget(button_to_back)
        self.add_widget(layout)
        

