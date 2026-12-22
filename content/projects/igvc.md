{
  "published": false,
  "title":"IGVC Autonomous Ground Vehicle",
  "organisation":"Robotics Club, IIT Delhi",
  "date":"2026", "status":"Ongoing", "order":2, "featured":true, "featured_order":2,
  "summary":"We’re developing a ground vehicle for the Intelligent Ground Vehicle Competition. The goal is to map its surroundings, estimate its position and plan a route around obstacles.",
  "categories":["Autonomous navigation","Robotic perception"],
  "technologies":["ROS 2","LiDAR","IMU","SLAM","Gazebo"]
}

## Technical approach

The proposed navigation pipeline fuses LiDAR scans with inertial measurements. Simultaneous localisation and mapping (SLAM) would let the vehicle update its map as it moves and estimate its position within that map.

The planning problem has two parts. The vehicle needs a route to its destination and a way to respond when it detects an obstacle along that route.

## Validation plan

Gazebo simulation is intended to test localisation, path planning and obstacle avoidance together before evaluating the vehicle on a physical course.
