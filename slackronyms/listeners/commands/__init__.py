from slack_bolt import App

from .define import define_callback

def register(app: App):
    app.command("/define")(define_callback)
