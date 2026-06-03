FROM python:3.14-alpine

# install system packages that don't come preinstalled on Alpine
RUN apk add bash

# declare default build args for later stages
ARG USER=compiler \
    USER_UID=1000 \
    GROUP=appgroup \
    GROUP_GID=1000

# set env vars for the user, including HOME
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    HOME=/home/${USER} \
    USER=${USER} \
    PATH="/${USER}/.local/bin:$PATH" \
    # update env for local pip installs
    # see https://docs.python.org/3/using/cmdline.html#envvar-PYTHONUSERBASE
    # since all `pip install` commands are in the context of $USER
    # $PYTHONUSERBASE is the location used by default
    PYTHONUSERBASE="/${USER}/.local" \
    # where to store the pip cache
    # https://pip.pypa.io/en/stable/cli/pip/#cmdoption-cache-dir
    PIP_CACHE_DIR="/${USER}/.cache/pip"

# create non-root $USER
RUN addgroup --gid ${GROUP_GID} ${GROUP} && \
    adduser --uid ${USER_UID} --ingroup ${GROUP} --shell /bin/bash --disabled-password ${USER}

# create directories and set permissions
RUN mkdir -p /$USER/app && \
    chown -R ${USER}:${GROUP} /${USER} && \
    # pip cache dir must be created and owned by the user to work with BuildKit cache
    mkdir -p ${PIP_CACHE_DIR} && \
    # own the parent directory of PIP_CACHE_DIR
    chown -R ${USER}:${GROUP} /${USER}/.cache

# switch to non-root $USER
USER $USER

# enter app directory
WORKDIR /$USER/app

# copy app code into image
COPY slackronyms .

# install python dependencies
RUN --mount=type=cache,id=pipcache,target=${PIP_CACHE_DIR},uid=${USER_UID},gid=${GROUP_GID} \
    python -m pip install --user --upgrade pip && \
    pip install --user -r requirements.txt

# configure container executable
ENTRYPOINT ["/bin/bash"]
CMD ["-c", "python ./app.py"]
