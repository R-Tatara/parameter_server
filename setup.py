from glob import glob
import os

from setuptools import find_packages, setup

package_name = 'parameter_server'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        (
            'share/' + package_name,
            ['package.xml'],
        ),
        (
            os.path.join('share', package_name, 'config'),
            glob('config/*.yaml'),
        ),
    ],
    install_requires=[
        'setuptools',
        'ament_index_python',
        'PyYAML',
    ],
    zip_safe=True,
    maintainer='roy',
    maintainer_email='rabumel.dpl@gmail.com',
    description='YAML parameter server',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'parameter_server_node = parameter_server.parameter_server_node:main',
        ],
    },
)