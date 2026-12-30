
import mujoco
import mujoco.viewer

# Update this with the absolute path to your MJCF model file.
xml_path = "/home/karunakar/mujoco_project/assets/robot_view.mjcf"

model = mujoco.MjModel.from_xml_path(xml_path)
data = mujoco.MjData(model)

# Enable Earth gravity
model.opt.gravity[:] = [0, 0, -9.81]

# Disable gravity
#model.opt.gravity[:] = [0, 0, 0]

# Reset simulation
mujoco.mj_resetData(model, data)

print("KBot loaded!")
print("Bodies:", model.nbody)
print("Joints:", model.njnt)
print("Actuators:", model.nu)
print("Gravity:", model.opt.gravity)

with mujoco.viewer.launch_passive(model, data) as viewer:

    viewer.cam.lookat[:] = [0, 0, 0.8]
    viewer.cam.distance = 2.5
    viewer.cam.azimuth = 90
    viewer.cam.elevation = -15

    while viewer.is_running():
        mujoco.mj_step(model, data)
        viewer.sync()

