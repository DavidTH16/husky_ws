from setuptools import find_packages, setup

package_name = 'data_sensor'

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
    maintainer='david',
    maintainer_email='jdavidtorres.h16@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
             'husky_imu_subscriber = data_sensor.imu_data_listener:main',
             'distance_sensor_node=data_sensor.lidar_data_listener:main'
        ],
    },
)
