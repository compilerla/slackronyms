import logging
import os

from listeners import register_listeners
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

logging.basicConfig(level=logging.DEBUG)

# From OAuth & Permissions tab
bot_user_oauth_token = os.environ.get("SLACK_BOT_TOKEN")

# From Basic Information tab's App-Level Tokens section
app_token = os.environ.get("SLACK_APP_TOKEN")

# Initialization
app = App(token=bot_user_oauth_token)

# Register Listeners
register_listeners(app)

# Start Bolt app
if __name__ == "__main__":
    # app.start(port=8080)
    SocketModeHandler(app, app_token).start()
