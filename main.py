from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

Window.clearcolor = (0.08, 0.08, 0.1, 1)  # Dark Background

class XenoMLBB(App):
    def build(self):
        root = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Header
        title = Label(
            text="XENO MLBB INJECTOR",
            font_size='24sp',
            bold=True,
            size_hint_y=None,
            height=60,
            color=(0, 0.85, 1, 1)
        )
        root.add_widget(title)

        # Status Label
        self.status = Label(
            text="Skin တစ်ခုခု ရွေးချယ်ပါ",
            font_size='16sp',
            size_hint_y=None,
            height=40
        )
        root.add_widget(self.status)

        # Skin List
        scroll = ScrollView()
        skin_box = BoxLayout(orientation='vertical', spacing=10, size_hint_y=None)
        skin_box.bind(minimum_height=skin_box.setter('height'))

        skins = [
            "Gusion - K' (KOF)",
            "Chou - Iori Yagami",
            "Fanny - Blade of Kibou",
            "Ling - Collector",
            "Restore Default Skins"
        ]

        for skin in skins:
            btn = Button(
                text=skin,
                size_hint_y=None,
                height=65,
                background_color=(0.15, 0.15, 0.2, 1),
                color=(1, 1, 1, 1)
            )
            btn.bind(on_press=self.inject_skin)
            skin_box.add_widget(btn)

        scroll.add_widget(skin_box)
        root.add_widget(scroll)
        return root

    def inject_skin(self, instance):
        self.status.text = f"Selected: {instance.text}"

if __name__ == '__main__':
    XenoMLBB().run()
