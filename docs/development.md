# Development

!!! info "See also"

    VS Code tutorial: [Remote development in Containers](https://code.visualstudio.com/docs/devcontainers/tutorial)

## Setting up the dev container

We include a [Dev Container](https://code.visualstudio.com/docs/devcontainers/containers) configuration to help with local testing and development.

First, follow the [Setup](../setup/) steps to create the app in your Slack workspace and load your keys into a `.env` file.

**The first time you run this project** you'll have to manually build the app container in your terminal, because the dev container is built from the app container.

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

!!! important
    After modifying app code, it will need to be restarted for the changes to take effect. Press <kbd>Ctrl</kbd>/<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>F5</kbd> to restart it (or click the refresh icon that appeared in the top menu bar). Your updated code will now be invoked the next time you run a command in Slack.

The app can be stopped with <kbd>Shift</kbd>+<kbd>F5</kbd> (or the stop icon in the top menu bar).

To exit the dev container, use the **Reopen Folder Locally** command.

## Run the tests

Python unit tests are written with [`pytest`](https://docs.pytest.org/en/latest/) and can be run when the dev container is open by using the VS Code Testing sidebar or in a terminal:

1. Open a new terminal

1. ```bash
   cd slackronyms/
   ```

1. ```bash
   pytest
   ```
