FROM osrf/ros:humble-desktop

SHELL ["/bin/bash", "-c"]

RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-opencv \
    python3-colcon-common-extensions \
    python3-rosdep \
    git \
    nano \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace/crazytaxi_ws

CMD ["bash"]
RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc