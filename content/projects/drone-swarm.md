{
  "title": "Synchronized Multi-Drone Swarm",
  "organisation": "Robotics Club, IIT Delhi · Inter IIT Tech Meet 15.0",
  "date": "November – December 2026", "order": 1, "featured": true, "featured_order": 1,
  "summary": "Four drones fly coordinated formations using an overhead camera for feedback. Hardware trials recorded a formation RMS error of 3 cm and a synchronisation spread of 0.02 seconds.",
  "cover": {
    "video": true,
    "src": "/assets/videos/drone-swarm.mp4",
    "poster": "/assets/videos/drone-swarm.jpg",
    "caption": "Indoor flight test with two drones flying above floor markers."
  },
  "categories": ["Multi-robot systems", "Computer vision", "Control"],
  "technologies": ["ROS 2", "ArUco", "PnP", "CAPT", "Gazebo SITL"]
}

## Problem statement

How can a group of drones reach a new formation at the same time while maintaining safe separation? Accurate position estimates are especially important when motion blurs the markers used to track the drones.

## Technical approach

The Drona Aviation challenge at Inter IIT Tech Meet 15.0 called for synchronised flight.

An overhead camera detects ArUco markers. Perspective-n-Point (PnP) estimates pose, and a Kalman filter estimates height. The vision pipeline runs at 30 frames per second, while the position-hold controller runs at 286 Hz.

The team used CAPT to assign destinations and plan coordinated paths, with minimum-jerk trajectories for smooth motion. Control barrier functions impose separation constraints.

## My contributions

I used ArUco markers and PnP to track four drones for closed-loop control. I built a 10 Hz global planner and a 50 Hz local planner, and used control barrier functions and geofencing to maintain separation.

I also built a graphical interface for mission planning, flight control, drone calibration and log replay. It included an emergency stop with a response time of 0.09 seconds.

## Challenges and solutions

At 1.6 m/s, a drone travels about 5.3 cm during a 33.3 ms exposure. Shortening the exposure to 3.7 ms brings that distance down to about 5.9 mm, an 88.9% reduction in motion during exposure.

## Results and validation

The hardware results below include fault testing for loss of the Wi-Fi link. The team also validated the system in Gazebo using software-in-the-loop simulation with up to ten drones.

| Measurement | Team result |
|:---|---:|
| XY localisation error | ≈ 1.5 cm |
| Detection rate | > 99% |
| Formation RMS error | 3.0 cm |
| Synchronisation lag spread | 0.02 s |
| Minimum separation | 0.34 m |
| Fault tests passed | 8 of 8 |
