# KBot Reinforcement Learning

## V1 – Loading KBot in MuJoCo Simulation

### Overview

This is the first milestone of the KBot Reinforcement Learning project.

The objective of V1 is to load the KBot robot model into the MuJoCo physics simulator and verify that the robot's model, links, joints, and simulation environment are configured correctly.

At this stage, the focus is only on loading and visualizing the robot in MuJoCo. No standing or walking controllers or reinforcement learning algorithms are implemented yet.

### Demo
[kbot_loading.webm](https://github.com/user-attachments/assets/b3083abf-e046-4370-aeac-36dfe026d9cc)

### Objectives

- Load the KBot MJCF model into MuJoCo.
- Initialize the MuJoCo simulation model and data.
- Configure Earth gravity.
- Visualize the robot using the MuJoCo passive viewer.
- Verify the number of bodies, joints, and actuators.
- Observe the robot's behavior under gravity.

### Project Structure

```text
kbot-reinforcement-learning/
│
├── assets/
│   └── (Robot model and mesh assets)
│
├── view_kbot.py
│
└── README.md
```

### Requirements

- Python 3
- MuJoCo
- MuJoCo Python bindings

Install MuJoCo:

```bash
pip install mujoco
```

### Robot Model

The KBot robot model is loaded using an MJCF (`.mjcf`) file.

Update the following variable with the correct absolute path to your MJCF model:

```python
xml_path = "kbot-reinforcement-learning/assets/robot_view.mjcf"
```

Ensure that all referenced mesh and asset files are available at the paths specified in the MJCF model.

### Running the Simulation

Navigate to the project directory:

```bash
cd kbot-reinforcement-learning
```

Run:

```bash
python view_kbot.py
```

The MuJoCo viewer should open and display the KBot robot.

### Expected Results

- KBot model loads successfully.
- Robot geometry and meshes are visible in the MuJoCo viewer.
- Bodies, joints, and actuators are reported in the terminal.
- Earth gravity is applied to the robot.
- Simulation runs continuously in the MuJoCo viewer.

### Current Status

**V1 – MuJoCo Model Loading: Completed**

The KBot model is successfully loaded and visualized in the MuJoCo simulation environment.

### Upcoming Milestones

| Version | Development Goal |
|---|---|
| V1 | Load KBot in MuJoCo |
| V2 | Implement robot standing |
| V3 | Implement robot walking |
| V4 | Develop reinforcement learning environment |
| V5 | Train locomotion policy using PPO |
| V6 | Evaluate learned walking behavior |

---

**Project:** KBot Reinforcement Learning  
**Simulator:** MuJoCo  
**Version:** V1 – Model Loading
