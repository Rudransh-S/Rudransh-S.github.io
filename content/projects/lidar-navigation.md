{
  "title": "3D LiDAR Mapping & Navigation System",
  "organisation": "Robotics Club, IIT Delhi · ABU Robocon 2026",
  "date": "December 2025 – January 2026",
  "summary": "A navigation pipeline combines 3D laser scans with inertial measurements to estimate motion and generate a 2D map for path planning and tracking.",
  "categories": ["Sensor fusion", "3D mapping", "Autonomous navigation"],
  "technologies": ["Unitree 3D LiDAR", "FAST-LIO", "OctoMap", "ROS 2", "Nav2"]
}

## Localisation and mapping

I fused Unitree LiDAR point clouds with IMU measurements using FAST-LIO to produce gravity-aligned odometry and point clouds.

I built an OctoMap pipeline that ray-casts the points into a 3D occupancy tree. Projecting the tree onto a plane produced a 2D occupancy map for ground navigation.

## Path planning and tracking

I integrated the map into the Nav2 costmap. The planner generated paths through the mapped environment, and the controller published velocity commands to track them.
