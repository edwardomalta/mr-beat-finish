from kivy.uix.boxlayout import BoxLayout
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.image import Image
from kivy.properties import NumericProperty
from kivy.metrics import dp

# Toggle -> Image
# normal/down -> source (on/of)
# PLayIndicatorButton -> PlayIndicatorLight
# buttons -> lights

# PlayIndicatorButton

class PlayIndicatorLight(Image):
    pass

class PlayIndicatorWidget(BoxLayout):
    nb_steps = 0
    left_align = NumericProperty()
    lights = []
    
    def set_current_step_index(self, index):
        if index >= len(self.lights):
            return
        for i in range (0, len(self.lights)):
            light = self.lights[i]
            if i == index:
                light.source = "images/indicator_light_on.png"
            else:
                light.source = "images/indicator_light_off.png"

    def set_nb_steps(self, nb_steps):
        if not nb_steps == self.nb_steps:
            # reconstruct my layout -> ad the buttons
            self.nb_steps = nb_steps
            self.clear_widgets()

            dummy_widget = Widget()
            dummy_widget.size_hint_x = None
            dummy_widget.width = self.left_align
            self.add_widget(dummy_widget)

            self.lights = []
            for i in range(0, nb_steps):
                light = PlayIndicatorLight()
                light.source = "images/indicator_light_off.png"
                self.lights.append(light)
                self.add_widget(light)