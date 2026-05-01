# rviz.launch.py — Lance RViz2 avec la configuration visuelle VBot
#
# Ce launch file est volontairement minimal pour rester découplé de Gazebo.
# On peut lancer RViz sur une machine séparée de celle qui fait tourner la simulation.
# L'argument 'config' permet de surcharger la config au besoin.

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    vbot_description_dir = get_package_share_directory('vbot_description')

    # Argument : chemin vers le fichier de config RViz
    rviz_config_arg = DeclareLaunchArgument(
        'rviz_config',
        default_value=os.path.join(vbot_description_dir, 'rviz', 'vbot_view.rviz'),
        description='Chemin vers le fichier de configuration RViz2 (.rviz)'
    )

    # Nœud RViz2
    # -d : charge la configuration au démarrage
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', LaunchConfiguration('rviz_config')],
        parameters=[{'use_sim_time': True}],
        output='screen'
    )

    return LaunchDescription([
        rviz_config_arg,
        rviz_node,
    ])


