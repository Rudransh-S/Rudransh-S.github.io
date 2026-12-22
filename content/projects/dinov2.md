{
  "title": "Vision-Based Object Verification Pipeline",
  "organisation": "Robotics Club, IIT Delhi",
  "date": "March – April 2026",
  "featured": true,
  "summary": "A robotic pick-and-place system uses colour and depth images to locate boxes, correct their orientation and classify each observation as real, fake or absent.",
  "categories": ["Robotic perception", "Computer vision"],
  "technologies": ["Intel RealSense", "RGB-D", "DINOv2"]
}

## Finding and aligning box faces

I combined colour masks in HSV and RGB with edges detected from abrupt changes in depth. Once the pipeline isolated a box face, I warped it into a square crop so the classifier could compare views taken from different angles.

## Object verification

I used DINOv2 to encode each crop as a feature vector. Rank-weighted voting gave closer matches more influence over the classification. A confidence threshold helped reject uncertain matches to reduce false positives.
