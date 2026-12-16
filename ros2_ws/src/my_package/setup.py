from setuptools import find_packages, setup

package_name = 'my_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ubuntu',
    maintainer_email='ubuntu@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'my_talker = my_package.first_pub:main',
            'my_listener = my_package.first_sub:main',
            'my_service = my_package.first_service:main',
            'my_service_client = my_package.first_service_client:main',
            'my_three_service = my_package.three_service:main',
            'my_param_talker = my_package.param_talker:main',
            'my_action_server = my_package.countdown_server:main',
            'my_action_client = my_package.countdown_client:main'
        ],
    },
)