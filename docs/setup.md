# Setup

Setting up this Slack app requires two main things:

1. A Slack workspace where you have permission to install apps (or can request it)
1. Standing up the application provided in the `slackronyms` folder of this repo somewhere it can run persistently

## 1. Create and install your Slack app

1. Open [https://api.slack.com/apps/new](https://api.slack.com/apps/new) and choose **From a manifest**.
1. Choose the workspace you want to install the application to.
1. Replace the contents of the JSON code block with the contents of [`manifest.json`](https://github.com/compilerla/slackronyms/blob/main/slackronyms/manifest.json).
1. Review the configuration and click **Create**.
1. Click **Install to Workspace** and **Allow** on the screen that follows. You'll then be redirected to the App Configuration dashboard.

The app is now "installed" in the workspace, but it won't do anything until it can connect to the running code.

## 2. Stand up the Python app

### Prerequisites

- An environment where you can run a Python 3.14 app
- A place to store the JSON file that holds the terms and definitions data
  - This could be the local filesystem of the Python app, if it's persistent (e.g., an EC2 instance).
  - If you use the container provided in `appcontainer/Dockerfile`, you'll need to store the file in some other location and configure the app to read and write from that.

### Environment Variables

Before you can run the app, you'll need to store some environment variables. If you're planning to use the containerized app, you can do this by creating a `.env` file and using the `docker compose` configuration provided in `compose.yml` to start the container.

1. Create a `.env` file from the sample at the root of the repo:

   ```sh
   cp .env.sample .env
   ```

1. Open your app's configuration page from [this list](https://api.slack.com/apps), click **OAuth & Permissions** in the left hand menu, then copy the Bot User OAuth Token. Paste it for `SLACK_BOT_TOKEN` in your `.env` file.
1. Click **Basic Information** from the left hand menu and follow the steps in the App-Level Tokens section to create an app-level token with the `connections:write` scope. Copy this token and paste it for `SLACK_APP_TOKEN` in your `.env` file.

### Running the application

A `Dockerfile` is provided in the `appcontainer` folder that will install necessary dependencies and run the app. To build and run it:

```sh
docker compose up app
```

You should see output in a new terminal indicating that the app is now running, and you should now be able to invoke it in your Slack test workspace! Try the `/define` command to confirm.
