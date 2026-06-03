FROM slackronyms:latest

# should match the version specified in terraform/pipeline/deploy.yml
ENV TF_VERSION="1.14.5"

# switch to root for package installation
USER root

# install system packages that don't come preinstalled on Alpine
RUN apk add git \
            nodejs \
            npm \
            openssh-client

# switch back to $USER
USER $USER

# install devcontainer requirements (azure-cli and pre-commit)
COPY .devcontainer/requirements.txt .devcontainer/requirements.txt
RUN pip install --no-cache-dir -r .devcontainer/requirements.txt

# install docs requirements
COPY docs/requirements.txt docs/requirements.txt
RUN pip install --no-cache-dir -r docs/requirements.txt

# install pre-commit environments in throwaway Git repository
# https://stackoverflow.com/a/68758943
COPY .pre-commit-config.yaml .
RUN git init . && \
    pre-commit install-hooks && \
    rm -rf .git
