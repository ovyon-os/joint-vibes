from setuptools import find_packages, setup

package_name = 'genesis_nav'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/nav.launch.py']),
        ('share/' + package_name + '/config', ['config/nav2_params.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='SYNOMIX Labs',
    maintainer_email='dev@synomix.ai',
    description='Navigation stack for JOINT VIBES',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'nav_manager = genesis_nav.nav_manager:main',
            'room_reacher = genesis_nav.room_reacher:main',
        ],
    },
)
