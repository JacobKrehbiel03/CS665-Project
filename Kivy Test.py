import kivy

from kivy.app import App
from kivy.app import Widget

from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput


from kivy.uix.screenmanager import ScreenManager, Screen

#note, a lot of my learning on how to use Kivy from the documentation/guide on Kivy.org
#https://kivy.org/doc/stable/guide/basic.html#quickstart


# class Screen2(GridLayout):

#     def __init__(self, **kwargs):
#         super(Screen2, self).__init__(**kwargs)
#         print("opening")
#         self.cols = 1
#         self.add_widget(Label(text = "Continue"))

#     #down means like click down, not down as in the direction
#     def on_touch_down(self, touch):
#         print(touch)


    


    



# class LoginScreen(GridLayout):

#     def to_page_2(instance, test):
#         print("pressed")
#         print(instance)
#         print(test)
#         #apparently screenmanageer is how this should be done
#         return Screen2()

    
#     def __init__(self, **kwargs):
#         super(LoginScreen, self).__init__(**kwargs)
#         self.cols = 2
#         self.add_widget(Label(text = "First Page"))
#         button_to_page = Button(text = "Button to Second Page")
#         button_to_page.bind(on_press = self.to_page_2)
#         self.add_widget(button_to_page)

#     #down means like click down, not down as in the direction
#     #seems like I cant have another touch down reciever, if I want button recieve
#     # def on_touch_down(self, touch):
        
#     #     print(touch)

    
# class MyApp(App):

#     def build(self):
#         return LoginScreen()


# if __name__ == '__main__':
#     MyApp().run()



class Screen2(Screen):

    def __init__(self, **kwargs):
        super(Screen2, self).__init__(**kwargs)
        print("opening")
        layout = GridLayout()
        layout.cols = 1
        layout.add_widget(Label(text = "Continue"))
        self.add_widget(layout)

    def on_touch_down(self, touch):
        print(touch)


class LoginScreen(Screen):

    def to_page_2(self,  test):
        # print("pressed")
        # print(test)
        # #should, do parent just once, to get to screen manager
        # print(self.parent.screen_names)

        screen2 = Screen2()
        self.parent.add_widget(screen2)
        self.parent.switch_to(screen2)

    
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
        layout = GridLayout()
        layout.cols = 2
        print("opened")
        layout.add_widget(Label(text = "First Page"))
        button_to_page = Button(text = "Button to Second Page")
        button_to_page.bind(on_press = self.to_page_2)
        layout.add_widget(button_to_page)
        self.add_widget(layout)

    #down means like click down, not down as in the direction
    #seems like I cant have another touch down reciever, if I want button recieve
    # def on_touch_down(self, touch):
        
    #     print(touch)

    
class MyApp(App):

    def build(self):
        sm = ScreenManager()

        screen1 = LoginScreen(name = "1")
        #screen2 = Screen2(name = "2")
        sm.add_widget(screen1)
        #sm.add_widget(screen2)


        #sm.switch_to(screen1)

        #print(sm.current)

        #sm.switch_to(screen2)
        sm.switch_to(screen1)
        return sm

if __name__ == '__main__':
    MyApp().run()