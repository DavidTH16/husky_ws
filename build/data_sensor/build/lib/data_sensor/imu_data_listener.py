import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from interfaces.msg import ImuData
import math

class HuskyImuSubscriber(Node):
    def __init__(self):
        super().__init__('husky_imu_subscriber')
        
        # create the publisher to send the info from IMU
        self.publisher= self.create_publisher(ImuData,'imu_talker',10)
        
        # Create subscriber for IMU data
        self.subscription = self.create_subscription(
            Imu,
            '/a300_00000/sensors/imu_0/data',
            self.imu_callback,
            10  
        )

        #timer to broadcast the imu_data  depending on the frequency
        #timer and callback
        # 1[Hz]   -----> 1 sec      500[Hz] -----> 0.002 sec
        # 100[hz] -----> 0.01 sec  1000[Hz] -----> 0.001 sec
        self.frequency=0.01
        self.timer=self.create_timer(self.frequency,self.publish_timer) 
        # Imu_data initialized 
        self.imu_data = ImuData()
        self.imu_data.roll = 0.0
        self.imu_data.pitch = 0.0
        self.imu_data.yaw = 0.0
        # Flag to publish once the first data was received
        self.data_received=False

        self.message_count = 0
        
 
    # callback to check the info from the IMU_sensor--------------------------------------------------------------------------------------
    def imu_callback(self, msg):
        self.message_count += 1
        
        # Extract orientation (quaternion)
        orientation = msg.orientation
        qx, qy, qz, qw = orientation.x, orientation.y, orientation.z, orientation.w
        
        # Convert quaternion to Euler angles (roll, pitch, yaw)
        roll, pitch, yaw = self.quaternion_to_euler(qx, qy, qz, qw)
               
        # Log IMU data (reduce frequency to avoid spam)
        #if self.message_count % 50 == 0:  # Log every 50th message
        self.get_logger().info(
            f'IMU Data (msg #{self.message_count}):\n'
            f'  Orientation (RPY): [{roll:.2f}, {pitch:.2f}, {yaw:.2f}] rad\n'
            f'  Orientation (RPY): [{math.degrees(roll):.1f},{math.degrees(pitch):.1f}, {math.degrees(yaw):.1f}] deg\n'
        )

            #publishing the info from the respective node
        #self.imu_data=ImuData()
        self.imu_data.roll=math.degrees(roll)
        self.imu_data.pitch=math.degrees(pitch)
        self.imu_data.yaw=math.degrees(yaw)

        # set flag as True
        self.data_received=True

    # callback to publish, set by the frequency
    def publish_timer(self):
        if self.data_received:
            print(f'Publishing at {1/self.frequency}[Hz]')
            self.publisher.publish(self.imu_data)
        #else:
            #print(f'Waiting data for IMU sensor')


    # Function to conver quaternion to euler angles roll, pitch and yaw-----------------------------------------------------------
    def quaternion_to_euler(self, x, y, z, w):

        # angle roll (x-axis rotation)
        sinr_cosp = 2 * (w * x + y * z)
        cosr_cosp = 1 - 2 * (x * x + y * y)
        roll = math.atan2(sinr_cosp, cosr_cosp)
        
        # angle Pitch (y-axis rotation)
        sinp = 2 * (w * y - z * x)
        if abs(sinp) >= 1:
            pitch = math.copysign(math.pi / 2, sinp)  # Use 90 degrees if out of range
        else:
            pitch = math.asin(sinp)
        
        # angle yaw (z-axis rotation)
        siny_cosp = 2 * (w * z + x * y)
        cosy_cosp = 1 - 2 * (y * y + z * z)
        yaw = math.atan2(siny_cosp, cosy_cosp)
        
        return roll, pitch, yaw


def main(args=None):
    rclpy.init(args=args)
    try:
        husky_imu_subscriber = HuskyImuSubscriber()
        rclpy.spin(husky_imu_subscriber)
    except KeyboardInterrupt:
        print('\nNode cancelled')
    finally:
        if rclpy.ok():
            husky_imu_subscriber.destroy_node()
            rclpy.shutdown()

if __name__ == '__main__':
    main()