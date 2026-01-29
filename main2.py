from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.card import MDCard
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.core.window import Window

# Simulate mobile size
Window.size = (360, 740)

KV = '''
#:import hex kivy.utils.get_color_from_hex

# 1. BANNER COMPONENT
<CommonIDBanner>:
    size_hint: None, None
    size: "280dp", "60dp"
    pos_hint: {"center_x": 0.5, "top": 0.95}
    radius: [20,]
    md_bg_color: 1, 1, 1, 1
    elevation: 2
    
    MDBoxLayout:
        orientation: 'vertical'
        alignment: {'center_x': 0.5, 'center_y': 0.5}
        
        MDLabel:
            text: "CST/23/SWE/01006"
            halign: "center"
            font_style: "Subtitle1"
            bold: True
            theme_text_color: "Custom"
            text_color: hex("#00334d")
            
        MDLabel:
            text: "Bashir Abdullahi Ali"
            halign: "center"
            font_style: "Caption"
            theme_text_color: "Custom"
            text_color: 0.3, 0.3, 0.3, 1
            bold: True

# 2. DASHBOARD BUTTON (CLEANED: No Question Mark, No "Label" text)
<DashboardGridItem@MDCard>:
    # Variables
    icon_source: "" 
    label_text: ""
    
    # Styling
    orientation: "vertical"
    padding: "10dp"
    spacing: "5dp"
    radius: [15,]
    elevation: 2
    ripple_behavior: True
    md_bg_color: 0.95, 0.95, 0.95, 1
    
    # Fixed height ensures scrolling works smoothly
    size_hint_y: None
    height: "120dp"
    
    # 1. IMAGE (Linked to your file)
    Image:
        source: root.icon_source
        size_hint: None, None
        size: "50dp", "50dp"
        pos_hint: {"center_x": 0.5}
        
    # 2. TEXT (Linked to your label)
    MDLabel:
        text: root.label_text
        halign: "center"
        font_style: "Caption"
        bold: True
        adaptive_height: True

ScreenManager:
    SplashScreen:
    LoginScreen:
    DashboardScreen:

# ------------------ SPLASH SCREEN ------------------
<SplashScreen>:
    name: 'splash'
    md_bg_color: hex("#00334d")
    
    CommonIDBanner:

    MDBoxLayout:
        orientation: 'vertical'
        pos_hint: {'center_x': 0.5, 'center_y': 0.70}
        adaptive_height: True
        spacing: "5dp"
        padding: [0, 100, 0, 0]
    
       
        Image:
            source: "images/nexalogo.png" 
            size_hint: None, None
            size: "250dp", "250dp"
            pos_hint: {"center_x": 0.5, "center_y": 60}
    MDBoxLayout:
        orientation: 'vertical'
        pos_hint: {'center_x': 0.5, 'center_y': 0.60}
        adaptive_height: True
        spacing: "5dp"
        padding: [0, 100, 0, 0]
            
            
        MDLabel:
            text: "Nexai"
            halign: "center"
            theme_text_color: "Custom"
            text_color: 1, 1, 1, 1
            font_style: "H3"
            bold: True
            pos_hint: {"center_y": 0.67}
            adaptive_height: True
            

        MDLabel:
            text: "AI-Powered Growth"
            halign: "center"
            theme_text_color: "Custom"
            text_color: 0.8, 0.8, 0.8, 1
            font_style: "Body1"
            adaptive_height: True

# ------------------ LOGIN SCREEN ------------------
<LoginScreen>:
    name: 'login'
    md_bg_color: 1, 1, 1, 1
    
    CommonIDBanner:

    MDBoxLayout:
        orientation: 'vertical'
        adaptive_height: True
        spacing: "10dp"
        pos_hint: {"center_x": 0.5, "center_y": 0.75}

        Image:
            source: "images/nexalogo.png" 
            size_hint: None, None
            size: "150dp", "150dp"
            pos_hint: {"center_x": 0.5}

    MDBoxLayout:
        orientation: 'vertical'
        adaptive_height: True
        spacing: "15dp"
        padding: [40, 20, 40, 20] 
        pos_hint: {"center_x": 0.5, "center_y": 0.50}

        MDLabel:
            text: "User-name"
            font_style: "Subtitle2"
            halign: "center"
            adaptive_height: True
            
        MDTextField:
            hint_text: "Enter your user-name"
            mode: "fill"
            fill_color_normal: 0.9, 0.9, 0.9, 1
            radius: [10, 10, 10, 10]
            halign: "center"
            text_align: "center"

        MDLabel:
            text: "Password"
            font_style: "Subtitle2"
            halign: "center"
            adaptive_height: True
                
        MDTextField:
            hint_text: "Enter your password"
            password: True
            mode: "fill"
            fill_color_normal: 0.9, 0.9, 0.9, 1
            radius: [10, 10, 10, 10]
            halign: "center"

        MDRaisedButton:
            text: "Submit"
            font_size: "18sp"
            pos_hint: {"center_x": 0.5}
            md_bg_color: hex("#3c4fa0")
            text_color: 1, 1, 1, 1
            size_hint_x: 0.8
            radius: [20,]
            elevation: 3
            on_release: app.root.current = 'dashboard'
                
        MDLabel:
            text: "forget password"
            halign: "center"
            font_style: "Caption"
            theme_text_color: "Custom"
            text_color: hex("#3c4fa0")
            adaptive_height: True
    MDBoxLayout:
        orientation: 'vertical'
        adaptive_height: True
        spacing: "15dp"
        padding: [40, 20, 40, 20] 
        pos_hint: {"center_x": 0.5, "center_y": 0.2}        

        MDLabel:
            text: "Create Account"
            halign: "center"
            font_style: "Subtitle1"
            bold: True
            theme_text_color: "Custom"
            text_color: hex("#00334d")
            adaptive_height: True

# ------------------ DASHBOARD SCREEN (SCROLLABLE) ------------------
<DashboardScreen>:
    name: 'dashboard'
    md_bg_color: 1, 1, 1, 1
    
    MDBoxLayout:
        orientation: 'horizontal'
        
        # SIDE BAR
        MDBoxLayout:
            orientation: 'vertical'
            size_hint_x: 0.18
            md_bg_color: 0.95, 0.95, 0.95, 1
            padding: [0, 20, 0, 20]
            spacing: 20
            
            MDIconButton:
                icon: "view-dashboard"
                theme_text_color: "Custom"
                text_color: hex("#0099ff")
            MDIconButton:
                icon: "robot"
            MDIconButton:
                icon: "brain"
            MDIconButton:
                icon: "account-group"
            MDIconButton:
                icon: "cog"
                pos_hint: {"center_x": 0.5}
            Widget: 

        # MAIN CONTENT AREA
        MDBoxLayout:
            orientation: 'vertical'
            padding: "15dp"
            spacing: "10dp"
            
            # HEADER (Fixed at top)
            MDBoxLayout:
                size_hint_y: None
                height: "70dp"   # Made it slightly taller to fit the color
                spacing: "2dp"
                padding: [10, 0, 10, 0] # [Left, Top, Right, Bottom] padding
                
                # 1. CHANGE BACKGROUND COLOR HERE
                # Currently set to your Dark Teal Brand Color. 
                # You can change it to hex("#ffffff") for white or any other color.
                md_bg_color: hex("#00334d") 
                
                # Optional: Rounded bottom corners for a modern look
                radius: [0, 0, 20, 20]
    
                
                Image:
                    source: "images/nexalogo.png"
                    size_hint: None, None
                    size: "60dp", "60dp"
                    pos_hint: {"center_y": 0.5}
                    shadow_color: 0, 0, 0, 0.5
                    shadow_offset: 0, -2    
                    
                MDTextField:
                    hint_text: "Search"
                    mode: "round"
                    icon_right: "magnify"
                    size_hint_y: None
                    height: "40dp"
                    pos_hint: {"center_y": 0.5}
                    width: self.parent.width * 0.5  # 100% of header width
                    fill_color: 1, 1, 1, 1
                    radius: [20,]

                    
                    
                MDIconButton:
                    icon: "bell-outline"
                    pos_hint: {"center_y": 0.5, "center_x": 0.3}
                    mbg_color: 1, 1, 1, 1
                    
                MDIconButton:
                    icon: "account-circle-outline" 
                    pos_hint: {"center_y": 0.5}
                    mbg_color: 1, 1, 1, 1

            
            # SCROLL VIEW WRAPPER
            ScrollView:
                do_scroll_x: False
                do_scroll_y: True
                bar_width: 1 # Hide scroll bar for cleaner look
                
                # THE GRID (Inside ScrollView)
                MDGridLayout:
                    cols: 2
                    spacing: "15dp"
                    padding: "10dp"
                    adaptive_height: True # CRITICAL: Allows scrolling
                    
                    DashboardGridItem:
                        icon_source: "images/robot.png"  
                        label_text: "AI Tutor"
                            
                    DashboardGridItem:
                        icon_source: "images/chart.png"
                        label_text: "Performance"

                    DashboardGridItem:
                        icon_source: "images/brain.png"
                        label_text: "Brainstorming"

                    DashboardGridItem:
                        icon_source: "images/mentor.png"
                        label_text: "Mentorship"

                    DashboardGridItem:
                        icon_source: "images/update.png"
                        label_text: "Updates"

                    DashboardGridItem:
                        icon_source: "images/course.png"
                        label_text: "Courses"
                    DashboardGridItem:
                        icon_source: "images/quiz.png"
                        label_text: "Quizzes"
                    DashboardGridItem:
                        icon_source: "images/forum.png" 
                        label_text: "Forum"   
                    DashboardGridItem:
                        icon_source: "images/calender.png"  
                        label_text: "Calendar"
                    DashboardGridItem:
                        icon_source: "images/note.png"  
                        label_text: "Notes"   
                    DashboardGridItem:
                        icon_source: "images/progress.png"  
                        label_text: "Progress"     
                        
                    # Added extras to demonstrate scrolling works!
                    DashboardGridItem:
                        icon_source: "images/setting.png"
                        label_text: "Settings"
'''

class CommonIDBanner(MDCard):
    pass

class SplashScreen(MDScreen):
    def on_enter(self):
        Clock.schedule_once(self.switch_to_login, 10)

    def switch_to_login(self, dt):
        self.manager.current = 'login'

class LoginScreen(MDScreen):
    pass

class DashboardScreen(MDScreen):
    pass

class NexaApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        return Builder.load_string(KV)

if __name__ == '__main__':
    NexaApp().run()