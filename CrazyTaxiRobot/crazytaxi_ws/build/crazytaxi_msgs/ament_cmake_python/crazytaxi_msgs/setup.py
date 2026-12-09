from setuptools import find_packages
from setuptools import setup

setup(
    name='crazytaxi_msgs',
    version='0.0.0',
    packages=find_packages(
        include=('crazytaxi_msgs', 'crazytaxi_msgs.*')),
)
