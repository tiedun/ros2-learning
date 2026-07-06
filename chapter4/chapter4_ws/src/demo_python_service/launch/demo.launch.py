import launch
import launch_ros

def generate_launch_description():
    action_declare_arg_model = launch.actions.DeclareLaunchArgument(
        'launch_model', default_value='cnn'
    )

    action_node_face_detect_node = launch_ros.actions.Node(
        package='demo_python_service',
        executable='face_detect_node',
        output='log',
        parameters=[{'face_locations_model': launch.substitutions.LaunchConfiguration(
            'launch_model', default='hog'
        )}],
    )

    action_node_face_detect_client_node = launch_ros.actions.Node(
        package='demo_python_service',
        executable='face_detect_client_node',
        output='log',
    )

    # 合成启动描述并返回
    launch_description = launch.LaunchDescription([
        action_declare_arg_model,
        action_node_face_detect_node,
        action_node_face_detect_client_node,
    ])

    return launch_description
