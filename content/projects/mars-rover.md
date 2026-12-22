{
  "title": "Mars Rover",
  "organisation": "Robotics Club, IIT Delhi · ABU Robocon 2026",
  "date": "September 2025 – July 2026",
  "featured": true,
  "summary": "A rocker-bogie rover with independently steerable wheels for uneven terrain. An isogrid chassis improved the strength-to-weight ratio by 66% while preserving load capacity.",
  "cover": {
    "video": true,
    "src": "/assets/videos/mars-rover.mp4",
    "poster": "/assets/videos/mars-rover.jpg",
    "caption": "Mars rover during an indoor test with a raised platform and competition blocks."
  },
  "categories": ["Mechanical design", "Locomotion", "Motor control"],
  "technologies": ["Fusion 360", "DDSM115 hub motors", "Field-oriented control"]
}

## Chassis and suspension

I optimised the chassis in CAD using an isogrid pattern of triangular ribs. The design retained its load-bearing capacity while improving the strength-to-weight ratio.

I built a rocker-bogie suspension with a differential pivot to balance the rover’s tilt and keep the wheels in contact with uneven ground. The design targeted obstacles approximately 20 cm high.

## Steering and control

I paired DDSM115 hub motors with a custom 180° swerve mechanism for omnidirectional steering. With field-oriented motor control, the rover reached a top speed of 1 m/s and achieved 1 cm positioning precision.
