cmake_minimum_required(VERSION 3.8)
project(amr_description)

find_package(ament_cmake REQUIRED)

install(DIRECTORY launch meshes robots rviz urdf
  DESTINATION share/${PROJECT_NAME}
)
install(FILES LICENSE NOTICE.md
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
