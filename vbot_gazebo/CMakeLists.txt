cmake_minimum_required(VERSION 3.8)
project(vbot_gazebo)

find_package(ament_cmake REQUIRED)

# Installe les dossiers dans le share du package pour qu'ils soient
# accessibles via get_package_share_directory('vbot_gazebo') à l'exécution
install(DIRECTORY
  worlds
  launch
  config
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
