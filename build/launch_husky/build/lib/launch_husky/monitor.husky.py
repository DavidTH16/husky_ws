from launch import LaunchDescription
from launch_ros.actions import Node

# describe the nodes to be used in the launch file 
# every node should inlcude 

def generate_launch_description():
    ld=LaunchDescription()

    imu_node=Node(
        package='data_sensor',
        executable='husky_imu_subscriber'
    )

    distance_node=Node(
        package='data_sensor',
        executable='distance_sensor_node'
    )

    ld.add_action(imu_node)
    ld.add_action(distance_node)
    return ld