from setuptools import find_packages, setup

package_name = 'genesis_ai'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/ai.launch.py']),

    ],
    install_requires=['setuptools', 'rclpy', 'sensor_msgs', 'cv_bridge', 'opencv-python', 'httpx', 'numpy'],
    zip_safe=True,
    maintainer='SYNOMIX Labs',
    maintainer_email='dev@synomix.ai',
    description='AI perception bridge for JOINT VIBES',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'perception_bridge = genesis_ai.perception_bridge:main',
        ],
    },
)
