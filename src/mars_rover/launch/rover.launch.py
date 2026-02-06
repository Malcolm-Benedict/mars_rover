from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    ld = LaunchDescription()

    rover_package_path = FindPackageShare('mars_rover')
    default_model_path = PathJoinSubstitution([rover_package_path,'urdf', 'rover.urdf'])
    default_rviz_config_path = PathJoinSubstitution([rover_package_path, 'rviz', 'urdf.rviz'])

    # These parameters are maintained for backwards compatibility
    #gui_arg = DeclareLaunchArgument(name='gui', default_value='true', choices=['true', 'false'], description='Flag to enable joint_state_publisher_gui')
    #ld.add_action(gui_arg)

    ld.add_action(IncludeLaunchDescription(
        PathJoinSubstitution([FindPackageShare('urdf_launch'), 'launch', 'description.launch.py']),
        launch_arguments={
            'urdf_package': 'mars_rover',
            'urdf_package_path': PathJoinSubstitution(['urdf', 'rover.urdf'])}.items()
    ))

    return ld
