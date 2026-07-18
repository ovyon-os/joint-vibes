from setuptools import find_packages, setup

package_name = 'genesis_core'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/core.launch.py']),
        ('share/' + package_name + '/config', ['config/robot_params.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='SYNOMIX Labs',
    maintainer_email='dev@synomix.ai',
    description='Core ROS 2 node for JOINT VIBES robot lifecycle',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'robot_lifecycle = genesis_core.robot_lifecycle:main',
            'system_monitor = genesis_core.system_monitor:main',
        ],
    },
)
