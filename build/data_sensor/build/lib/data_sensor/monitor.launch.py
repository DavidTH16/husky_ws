from launch import LaunchDescription
from launch_ros.actions import Node

# describe the nodes to be used in the launch file 
# every node should inlcude 

def generate_launch_description():
    ld=LaunchDescription()

    imu_husky_node=Node(
        package='data_sensor',
        executable='imu_data_listener'
    )

    lidar_husky_node=Node(
        package='data_sensor',
        executable='lidar_data_listener'
    )

    ld.add_action(imu_husky_node)
    ld.add_action(lidar_husky_node)

    return ld