cmake_minimum_required(VERSION 3.8)
project(cpp_python_latency_comparison)

# --- 1. Find all necessary packages ---
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_components REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(builtin_interfaces REQUIRED)

# --- 2. Generate the custom message interface ---
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/Latency.msg"
  DEPENDENCIES builtin_interfaces
)

# --- 3. Build the composable node library ---
add_library(${PROJECT_NAME}_components SHARED
  src/cpp/image_publisher.cpp
  src/cpp/image_subscriber.cpp
)
# Add package-level dependencies
ament_target_dependencies(${PROJECT_NAME}_components
  rclcpp
  rclcpp_components
  sensor_msgs
)
# ★ 修正: 生成されたC++メッセージライブラリに直接リンクする (最も確実な方法)
target_link_libraries(${PROJECT_NAME}_components
  ${PROJECT_NAME}__rosidl_typesupport_cpp
)
rclcpp_components_register_nodes(${PROJECT_NAME}_components
  "cpp_latency::ImagePublisher"
  "cpp_latency::ImageSubscriber"
)

# --- 4. Build the standalone executables ---
add_executable(publisher_standalone src/cpp/image_publisher.cpp)
ament_target_dependencies(publisher_standalone
  rclcpp
  sensor_msgs
  rclcpp_components
)
target_compile_definitions(publisher_standalone PRIVATE STANDALONE)

add_executable(subscriber_standalone src/cpp/image_subscriber.cpp)
ament_target_dependencies(subscriber_standalone
  rclcpp
  sensor_msgs
  rclcpp_components
)
# ★ 修正: こちらも同様に、生成されたC++メッセージライブラリに直接リンクする
target_link_libraries(subscriber_standalone
  ${PROJECT_NAME}__rosidl_typesupport_cpp
)
target_compile_definitions(subscriber_standalone PRIVATE STANDALONE)


# --- 5. Install all artifacts ---
install(TARGETS
  ${PROJECT_NAME}_components
  publisher_standalone
  subscriber_standalone
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION lib/${PROJECT_NAME}
)
install(PROGRAMS
  src/python/image_publisher.py
  src/python/image_subscriber.py
  DESTINATION lib/${PROJECT_NAME}
)
install(DIRECTORY
  launch
  msg
  DESTINATION share/${PROJECT_NAME}
)
ament_package()
