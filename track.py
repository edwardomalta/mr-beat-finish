from kivy.uix.boxlayout import BoxLayout
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.metrics import dp


class TrackStepButton(ToggleButton):
    pass

class TrackSoundButton(Button):
    pass

class TrackWidget(BoxLayout):
    def __init__(self, sound, audio_engine, track_source, track_nb_steps, steps_left_align, **kwargs):
        super(TrackWidget, self).__init__(**kwargs)
        
        self.audio_engine = audio_engine
        self.sound = sound
        self.track_nb_steps = track_nb_steps
        self.track_source = track_source
        # self.track_source = audio_engine.create_track(sound.samples, 120)
        
        group_sound_button = BoxLayout()
        group_sound_button.size_hint_x = None
        group_sound_button.width = steps_left_align

        sound_button = TrackSoundButton()
        sound_button.text = sound.displayname
        sound_button.on_press = self.on_sound_button_press
        group_sound_button.add_widget(sound_button)
        
        separator_image = Image(source="images/track_separator.png")
        separator_image.size_hint_x = None
        separator_image.width = dp(15)
        group_sound_button.add_widget(separator_image)

        self.add_widget(group_sound_button)
        
        self.step_buttons = []
        image_normal = ["images/step_normal1.png", "images/step_normal2.png"]
        image_down = "images/step_down.png"
        BLOCK_SIZE = 4
        for i in range(0, self.track_nb_steps):
            img_index = (i // BLOCK_SIZE) % len(image_normal)
            step_button = TrackStepButton()
            step_button.background_normal = image_normal[img_index]
            step_button.background_down = image_down
            step_button.bind(state=self.on_step_button_state)
            self.step_buttons.append(step_button)
            self.add_widget(step_button)
    
    def on_sound_button_press(self):
        self.audio_engine.play_sound(self.sound.samples)

    def on_step_button_state(self, widget, value):
        steps = []
        for i in range(0, self.track_nb_steps):
            if self.step_buttons[i].state == 'down':
                steps.append(1)
            else:
                steps.append(0)
        self.track_source.set_steps(steps)