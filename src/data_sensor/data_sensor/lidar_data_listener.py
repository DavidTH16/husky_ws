import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Float32
import numpy as np

class DistanceSensorNode(Node):
    def __init__(self):
        super().__init__('distance_sensor_node')

        # Publisher for distance measurements
        self.distance_publisher = self.create_publisher(
            Float32,
            'lidar_talker',
            10
        )
        
        # Create subscriber for LiDAR data
        self.subscription = self.create_subscription(
            LaserScan,
            '/a300_00000/sensors/lidar2d_0/scan',
            self.lidar_callback,
            10
        )
        
        #timer to broadcast the imu_data  depending on the frequency
        #timer and callback
        # 1[Hz]   -----> 1 sec      500[Hz] -----> 0.002 sec
        # 100[hz] -----> 0.01 sec  1000[Hz] -----> 0.001 sec
        self.frequency=0.01
        self.timer=self.create_timer(self.frequency,self.publish_timer) 
        # Initialize the distance
        self.distance_msg=Float32()
        self.distance_msg.data=0.0
        #Flag to send data once it is received
        self.data_received=False
        
    def lidar_callback(self, msg):
        
        # Convert ranges to numpy array for easier processing
        ranges = np.array(msg.ranges)
        
        # Filter out invalid readings
        valid_ranges = ranges[(ranges >= msg.range_min) & (ranges <= msg.range_max) & np.isfinite(ranges)]
        
        if len(valid_ranges) > 0:
            # Get the closest distance
            closest_distance = float(np.min(valid_ranges))  # Explicitly convert to float
            
            # Create and publish the distance message
            #distance_msg = Float32()
            self.distance_msg.data = closest_distance
            #self.distance_publisher.publish(distance_msg)
            self.get_logger().info(f'Closest object distance: {closest_distance:.2f} meters')
            self.data_received=True
        #else:
            #self.get_logger().warn('No valid range measurements')

    def publish_timer(self):
        if self.data_received:
            print(f'Publishing at {1/self.frequency}[Hz]')
            self.distance_publisher.publish(self.distance_msg)

def main(args=None):
    rclpy.init(args=args)
    
    try:
        distance_sensor = DistanceSensorNode()
        rclpy.spin(distance_sensor)
    except KeyboardInterrupt:  
        print("\nNode cancelled")
    finally:  
        if rclpy.ok():
            distance_sensor.destroy_node()
            rclpy.shutdown()

if __name__ == '__main__':
    main()