# amr_description

URDF model of the ADATA AMR50 for ROS 2 Humble.

| Model | File | Content |
|---|---|---|
| Base | `robots/amr50_base.urdf.xacro` | Chassis, wheels, 2 lidars, 2 cameras, 4 ultrasonic sensors |
| Nurse | `robots/amr50_nurse.urdf.xacro` | Base + cabinet, panel PC, top camera |

> The sensor and body positions come from the CAD model and a few height measurements. They have not been fully checked on a robot. Calibrate the sensors on your own robot before you rely on them.

## Use

`realsense2_description` must be in the same workspace (it is part of [realsense-ros](https://github.com/adata-ai/realsense-ros)).

```bash
colcon build --packages-up-to amr_description
source install/setup.bash
ros2 launch amr_description display.launch.py                 # nurse, with RViz
ros2 launch amr_description display.launch.py variant:=base
ros2 launch amr_description display.launch.py rviz:=false     # TF and /robot_description only
```

## Frames

`base_link` is the middle of the drive axle, 0.075 m above the floor: x forward, y left, z up. Values are in metres and relative to `base_link`.

| Frame | x, y, z | Direction |
|---|---|---|
| `base_footprint` | 0, 0, -0.075 | On the floor |
| `front_laser` | 0.200, -0.160, 0.145 | Upside down, yaw 135° |
| `rear_laser` | -0.200, 0.160, 0.145 | Upside down, yaw -45° |
| `front_stereo_camera_link` | 0.250, 0, 0.195 | Forward |
| `rear_stereo_camera_link` | -0.250, 0, 0.195 | Backward |
| `top_stereo_camera_link` (nurse) | 0.0807, 0.0175, 1.3120 | Forward |
| `front_ultrasound` | 0.250, 0, 0.065 | Forward |
| `rear_ultrasound` | -0.250, 0, -0.010 | Backward |
| `left_ultrasound`, `right_ultrasound` | 0.1235, ±0.210, -0.010 | Left, right |

### Camera frames

As in `realsense2_description`, `camera_link` is the left infrared imager, where depth is measured from. It is not the RGB lens. It sits 17.5 mm to the left of the housing centre.

The top camera follows this rule. The front and rear cameras are still placed at the housing centre (y = 0), so their real origin can be 17.5 mm to the side.

## Limits

- All joints are fixed, including the wheels. The casters do not swivel.
- There are no masses or inertias, so the model is not ready for physics simulation.
- Collision shapes are simple boxes. The wheels have none.

## License

Apache 2.0, see [LICENSE](LICENSE). Third-party models are listed in [NOTICE.md](NOTICE.md).
