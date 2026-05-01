# simulation.launch.py — Lance Gazebo avec le monde appartement + TurtleBot3 Waffle
#
# Ce fichier orchestre 4 processus :
#   1. gzserver — le moteur physique Gazebo (charge le monde)
#   2. gzclient — l'interface graphique Gazebo
#   3. robot_state_publisher — publie l'arbre TF statique depuis l'URDF
#   4. spawn_entity — instancie le robot dans Gazebo
#
# Analogie : c'est comme monter une pièce de théâtre.
#   - gzserver = la scène physique (la mécanique, les collisions)
#   - gzclient = ce que le public voit (le rendu graphique)
#   - robot_state_publisher = le script (comment le robot est articulé)
#   - spawn_entity = faire entrer l'acteur en scène

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    # ----------------------------------------------------------------
    # Répertoires des packages
    # ----------------------------------------------------------------
    vbot_gazebo_dir = get_package_share_directory('vbot_gazebo')
    gazebo_ros_dir = get_package_share_directory('gazebo_ros')
    tb3_description_dir = get_package_share_directory('turtlebot3_description')

    # ----------------------------------------------------------------
    # URDF du TurtleBot3 Waffle
    # On lit le fichier pré-compilé fourni par turtlebot3_description.
    # robot_state_publisher a besoin du contenu XML, pas d'un chemin.
    # ----------------------------------------------------------------
    turtlebot3_model = os.environ.get('TURTLEBOT3_MODEL', 'waffle')
    urdf_path = os.path.join(
        tb3_description_dir, 'urdf',
        f'turtlebot3_{turtlebot3_model}.urdf'
    )
    with open(urdf_path, 'r') as f:
        robot_description_content = f.read()

    # ----------------------------------------------------------------
    # Arguments configurables
    # ----------------------------------------------------------------
    world_arg = DeclareLaunchArgument(
        'world',
        default_value=os.path.join(vbot_gazebo_dir, 'worlds', 'apartment.world'),
        description='Chemin absolu vers le fichier .world Gazebo à charger'
    )

    x_pose_arg = DeclareLaunchArgument(
        'x_pose',
        default_value='-3.0',
        description='Position initiale du robot sur l\'axe X (mètres)'
    )

    y_pose_arg = DeclareLaunchArgument(
        'y_pose',
        default_value='-2.0',
        description='Position initiale du robot sur l\'axe Y (mètres)'
    )

    yaw_arg = DeclareLaunchArgument(
        'yaw',
        default_value='0.0',
        description='Orientation initiale du robot (radians, autour de Z)'
    )

    # ----------------------------------------------------------------
    # 1. gzserver — moteur physique avec notre monde
    # gzserver.launch.py accepte l'argument 'world' contrairement
    # à gazebo.launch.py qui lance un monde vide par défaut.
    # ----------------------------------------------------------------
    gzserver = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_ros_dir, 'launch', 'gzserver.launch.py')
        ),
        launch_arguments={
            'world': LaunchConfiguration('world'),
        }.items()
    )

    # ----------------------------------------------------------------
    # 2. gzclient — interface graphique Gazebo
    # Séparé de gzserver : on peut faire tourner la simulation
    # sans fenêtre graphique (mode headless) en ne lançant pas gzclient.
    # ----------------------------------------------------------------
    gzclient = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_ros_dir, 'launch', 'gzclient.launch.py')
        )
    )

    # ----------------------------------------------------------------
    # 3. robot_state_publisher
    # Publie les transformations TF entre les frames du robot
    # (base_link → base_scan, base_link → camera_link, etc.)
    # à partir de la description URDF.
    # Sans ce nœud, RViz ne sait pas où sont les capteurs.
    # ----------------------------------------------------------------
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description_content,
            'use_sim_time': True,
        }],
        output='screen'
    )

    # ----------------------------------------------------------------
    # 4. spawn_entity
    # Ce nœud se connecte à Gazebo et lui demande d'instancier le robot.
    # Il récupère le modèle depuis le topic /robot_description
    # (publié par robot_state_publisher ci-dessus).
    # ----------------------------------------------------------------
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        name='spawn_entity',
        arguments=[
            '-entity', f'turtlebot3_{turtlebot3_model}',
            '-topic', 'robot_description',
            '-x', LaunchConfiguration('x_pose'),
            '-y', LaunchConfiguration('y_pose'),
            '-Y', LaunchConfiguration('yaw'),
        ],
        output='screen'
    )

    return LaunchDescription([
        world_arg,
        x_pose_arg,
        y_pose_arg,
        yaw_arg,
        gzserver,
        gzclient,
        robot_state_publisher,
        spawn_entity,
    ])
