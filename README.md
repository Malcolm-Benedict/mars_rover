# Project 2: Mars Rover
### Written by: Malcolm Benedict
### Last updated: 2/6/2026 
### Contact: mmbenedi@mtu.edu
This project demonstrates URDFs, launch files and frame transforms in ROS, as well as visually demonstrating gimbal lock. The project is built around mars rover *Temperance*, a novel wheeled robot constructed entirely of cylinders and rectangular prisms to save on machining costs. Additionally, *Temperance* has a three axis camera pod which can be ued to demonstrate gimbal lock.
## Instructions
1) First, clone repository into an appropriate workspace
2) In the root of the workspace run the following command: 
    ~~~ 
    $ colcon build
    ~~~

    This will build the packages.
3) In the root of the workspace run the following command: 
   ~~~
   $ source install/setup.bash
   ~~~
4) Next, run the package with the following:
    ~~~
    $ ros2 launch mars_rover rover.launch.py
    ~~~
    This should initialize all nodes, launching rviz and rqt to visualize and control the robot.

*Note that this project id dependent on rqt, rviz, and robot_state_publisher. While these should all be installed, if they are not, please follow the steps for your computer at: https://docs.ros.org/en/jazzy/Installation.html*

5) You should see the *Temperance* rover rendered in the rviz environment. 
6) To control the camera pod, select the '/camera_input_euler' or the '/camera_input_quaternion' topics in rqt. If they do not show up immediately, try refreshing the page. 
7) Select a frequency, such as 1 Hz, and hit the '+' button to start a publisher. 
8) Expand the publisher and input your desired angle under "expression" (in rads for Euler)
9) Click the checkbox next to the topic in the left to start publishing. You should see the camera pod move to the selected orientation.

It is also possiable to control the robot via sliders. To do so, edit the rover.launch.py file and replace line 52 with the following:
~~~
default_value='False',
~~~
Save the file and follow steps 2-4.
 
## Gimbal Lock

The camera pod ordinarily has three degrees of freedom: It can yaw about the x-axis, pitch about the y-axis, and roll about the z-axis. Because of the nature of the joints, rotation is sequential—yawing moves all subsequent axes, but rolling does not affect any previous axes. This can also be used to elegantly demonstrate the concept of gimbal lock. Ordinarily, with three free rotating joints, the system should have three degrees of freedom. However, if the yaw is set specific values, such as pi/2 (1.57) rad, atypical behavior can be observed. The z-axis has become aligned with with the original x-axis, so rotating either one produces the same motion. Because of this, a degree of freedom has been lost, until the yaw is changed. This problem will occur for any values witch cause other axises to align, typically multiples of pi/4. The phenomenon exists both in physical systems, such as the camera pod, but also in purely mathematical ones which use sequential rotation. This is why quaternions are typically preferred for rotation, as they are not subject to this issue.

![Output Rviz Image](images/Screenshot%20from%202026-02-06%2019-23-01.png)

*Temperance* in it's starting position. the camera can be rolled, pitched and yawed.

![Output Rviz Image](images/Screenshot%20from%202026-02-06%2019-23-31.png)

*Temperance* with the camera in gimbal lock. The first and third axes are aligned.

![Output Rviz Image](images/Screenshot%20from%202026-02-06%2019-25-21.png)

Yawing and rolling have become the same effective movement. The only way to correct this is by altering the pich to bring them out of alignment. (It is somewhat hard to convey by still images, but can be seen clearly, especially when using the gui.)