# Slackronyms

A Slack bot to help teams keep track of acronyms and other abbreviations.

## Setup

### Create Your Slack App

1. Open [https://api.slack.com/apps/new](https://api.slack.com/apps/new) and choose **From a manifest**.
1. Choose the workspace you want to install the application to.
1. Replace the contents of the JSON code block with the contents of [`manifest.json`](slackronyms/manifest.json).
1. Review the configuration and click **Create**.
1. Click **Install to Workspace** and **Allow** on the screen that follows. You'll then be redirected to the App Configuration dashboard.

### Environment Variables

Before you can run the app, you'll need to store some environment variables.

1. Create a `.env` file from the sample at the root of the repo:

   ```sh
   cp .env.sample .env
   ```

1. Open your app's configuration page from [this list](https://api.slack.com/apps), click **OAuth & Permissions** in the left hand menu, then copy the Bot User OAuth Token. Paste it for `SLACK_BOT_TOKEN` in your `.env` file.
1. Click **Basic Information** from the left hand menu and follow the steps in the App-Level Tokens section to create an app-level token with the `connections:write` scope. Copy this token and paste it for `SLACK_APP_TOKEN` in your `.env` file.

### Developing in a VS Code dev container

We include a [Dev Container](https://code.visualstudio.com/docs/devcontainers/containers) configuration to help with local testing and development.

**The first time you run this project**, you'll have to manually build the app container in your terminal, because the dev container is built from the app container.

```sh
docker compose build app
```

From there, connect to the dev container to begin working on the project:

1. Open the repository directory in VS Code
1. <kbd>Ctrl</kbd>/<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> to bring up the Command Palette
1. Start typing `devcontainers` to filter the command list
1. Select **Rebuild and Reopen in Container** to start from scratch
1. Select **Reopen in Container** to reopen the last dev container used

Once inside the dev container, you have to manually start the app by pressing <kbd>F5</kbd> (or switch the primary sidebar to Run and Debug and click the play button).

You should see output in a new terminal indicating that the app is now running, and you should now be able to invoke it in your Slack test workspace! Try the `/define` command to confirm.

After modifying app code, it will need to be restarted for the changes to take effect. Press <kbd>Ctrl</kbd>/<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>F5</kbd> to restart it (or click the refresh icon that appeared in the top menu bar).

The app can be stopped with <kbd>Shift</kbd>+<kbd>F5</kbd> (or the stop icon in the top menu bar).

To exit the dev container, use the **Reopen Folder Locally** command.

## Project Structure

This project was generated from Slack's [Bolt for Python template app](https://github.com/slack-samples/bolt-python-starter-template), which provided the basis for the code found in the `slackronyms` folder.

### `manifest.json`

`manifest.json` is a configuration for Slack apps. With a manifest, you can create an app with a pre-defined configuration, or adjust the configuration of an existing app.

### `app.py`

`app.py` is the entry point for the application, which gets run to start the server. This project aims to keep this file as thin as possible, primarily using it as a way to route inbound requests.

### `/listeners`

Every incoming request is routed to a "listener". Inside this directory, listeners are grouped based on the Slack Platform feature used, so `/listeners/shortcuts` handles incoming [Shortcuts](https://docs.slack.dev/interactivity/implementing-shortcuts/) requests, `/listeners/views` handles [View submissions](https://api.slack.com/reference/interaction-payloads/views#view_submission) and so on.

Slackronyms currently only implements a slash command listener for the `/define` command, which is found in [`/listeners/commands/define.py`](slackronyms/listeners/commands/define.py), but the other sample listeners are included in the codebase while we work out what other features we might want to leverage.

## License

[Apache 2.0](LICENSE)

Parts derived from the Slack's Bolt for Python template app are licensed under the [MIT License](https://github.com/slack-samples/bolt-python-starter-template/blob/main/LICENSE).
