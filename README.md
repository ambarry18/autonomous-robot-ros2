# VBot — Navigation Autonome avec SLAM Visuel (ROS 2)

Robot mobile naviguant de façon autonome grâce au SLAM et Nav2 dans ROS 2 Humble.

## Statut des jalons

| Jalon | Description | Statut |
|-------|-------------|--------|
| 1 | Structure du workspace + repo Git | ✅ |
| 2 | Robot fonctionnel dans Gazebo avec monde personnalisé | ✅ |
| 3 | Fondations tf2, données capteurs, premiers nœuds perception | ⏳ |
| 4 | SLAM — Cartographier l'environnement | ⏳ |
| 5 | Navigation autonome avec Nav2 | ⏳ |
| 6 | Perception avancée + polish GitHub | ⏳ |

## Prérequis

- Ubuntu 22.04
- ROS 2 Humble Hawksbill
- Gazebo Classic
- TurtleBot3 packages (`export TURTLEBOT3_MODEL=waffle`)

## Lancement rapide

```bash
# Build du workspace
cd ~/vbot_ws
colcon build --symlink-install
source install/setup.bash

# Terminal 1 — Simulation Gazebo
ros2 launch vbot_gazebo simulation.launch.py

# Terminal 2 — Visualisation RViz
ros2 launch vbot_description rviz.launch.py

# Terminal 3 — Téléopération (optionnel)
ros2 run turtlebot3_teleop teleop_keyboard
```

## Architecture des packages

| Package | Rôle |
|---------|------|
| `vbot_description` | Modèle robot, config RViz |
| `vbot_gazebo` | Simulation, monde personnalisé |
| `vbot_slam` | Configuration SLAM Toolbox |
| `vbot_navigation` | Configuration Nav2 |
| `vbot_perception` | Nœuds de traitement capteurs |
