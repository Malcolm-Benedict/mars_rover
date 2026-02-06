# Joint Transformer
# Written by Malcolm Benedict, mmbenedi@mtu.edu
# Last Rev. 2/6/26
# Set up a ROS2 node to update joint angles

import rclpy
import math as m
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy, HistoryPolicy
from geometry_msgs.msg import Quaternion, Vector3
from sensor_msgs.msg import JointState
from rclpy.clock import Clock

class JointTransformer(Node):

    def __init__(self):
        super().__init__('joint_transformer')

        #define publishers
        publisher_qos_profile = QoSProfile(depth=10, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.joint_state_publisher = self.create_publisher(JointState, '/joint_states', publisher_qos_profile)

        #define subscribers
        subscription_qos_profile = QoSProfile(history=HistoryPolicy.KEEP_ALL, reliability=ReliabilityPolicy.BEST_EFFORT)
        self.quaternion_subscription = self.create_subscription(Quaternion,'/camera_input_quaternion', self.quaternion_callback, subscription_qos_profile)
        self.euler_subscription = self.create_subscription(Vector3,'/camera_input_euler', self.euler_callback, subscription_qos_profile)

        self.timer = self.create_timer(0.1, self.timer_callback)
        self.camera_roll = 0.0
        self.camera_pitch = 0.0
        self.camera_yaw = 0.0
        self.i = 0

    def euler_callback(self,msg):
        """
        process messages published to the /camera_input_euler topic
        """
        self.camera_yaw = msg.z
        self.camera_pitch = msg.y
        self.camera_roll = msg.x

    def quaternion_callback(self,msg):
        """
        process messages published to the /camera_input_quaternion topic
        """
        euler_angles = convertQuaternionToEuler(msg)
        self.camera_yaw = euler_angles.z,
        self.camera_pitch = euler_angles.y,
        self.camera_roll = euler_angles.x

    def timer_callback(self):
        """
        Publish updated joint states at a rate of 10Hz
        
        """
        joint_state = JointState()
        joint_state.header.stamp = Clock().now().to_msg()
        joint_state.header.frame_id = 'base_link'
        joint_state.name = [
            'base_link_hub_1',
            'base_link_hub_2',
            'hub_1_axle_a',
            'hub_1_axle_b',
            'hub_2_axle_c',
            'hub_2_axle_d',
            'camera_boom_camera_base',
            'camera_riser_camera_pitch',
            'camera_pitch_camera_body'
        ]
        joint_state.position = [            
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
        self.camera_roll,
        self.camera_pitch,
        self.camera_yaw
        ]
        joint_state.velocity = []
        joint_state.effort = []
        self.joint_state_publisher.publish(joint_state)
        self.i += 1

def convertQuaternionToEuler(q:Quaternion) -> Vector3:
    """
    Some code to convert quaternions to euler angles. ROS (correctly) discourages the use of Euler angles, so they are stored as a Vector3
    """
    output = Vector3()
    
    t0 = +2.0 * (q.w * q.x + q.y * q.z)
    t1 = +1.0 - 2.0 * (q.x * q.x + q.y * q.y)
    output.x = m.atan2(t0, t1)
     
    t2 = +2.0 * (q.w * q.y - q.z * q.x)
    t2 = +1.0 if t2 > +1.0 else t2
    t2 = -1.0 if t2 < -1.0 else t2
    output.y = m.asin(t2)
     
    t3 = +2.0 * (q.w * q.z + q.x * q.y)
    t4 = +1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    output.z = m.atan2(t3, t4)
     
    return output


def main(args=None):
    rclpy.init(args=args)
    joint_transformer = JointTransformer()
    rclpy.spin(joint_transformer)
    joint_transformer.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()