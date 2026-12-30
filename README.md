# amr_description

威剛智聯 AMR50 的 ROS 2 機器人描述（URDF）：外觀、感測器位置和 TF frame。用途：

- 在 RViz 顯示車子，並把前、後 LiDAR 和相機的資料放在同一個座標系。
- 提供 `base_link` 到每個感測器的 TF，給你自己的定位、導航或避障程式使用。

產品介紹見[威剛智聯官網](https://www.adata-ai.com/)。

| base | nurse |
|---|---|
| ![AMR50 base](docs/rviz_base.png) | ![AMR50 nurse](docs/rviz_nurse.png) |
| `robots/amr50_base.urdf.xacro` | `robots/amr50_nurse.urdf.xacro` |
| 底盤、輪子、2 顆 LiDAR、2 顆相機、4 顆超音波 | base 加上櫃體、平板電腦、上層相機 |

圖中座標軸：紅＝x、綠＝y、藍＝z。

> **注意：** 感測器和車體的位置來自設計圖，並和實車核對過，數值大致相符。每台車組裝時會有些微誤差，用在定位、避障或對接之前，請先在自己的車上校正。

## 執行環境

適用 ROS 2 Humble。以下指令都在 **container 裡**執行，container 的建立和進入方式見 [amr_dev_docker](https://github.com/adata-ai/amr_dev_docker) 的 README。

## 取得原始碼

相機外觀引用 `realsense2_description`，它在 [realsense-ros](https://github.com/adata-ai/realsense-ros) 裡，兩個 repo 要放在同一個 workspace：

```bash
mkdir -p ~/amr_dev/ros2_ws/src
cd ~/amr_dev/ros2_ws/src
git clone -b main https://github.com/adata-ai/amr_description.git
git clone -b main https://github.com/adata-ai/realsense-ros.git
```

已經有 `realsense-ros` 時，不用再 clone 一次。

## 編譯

```bash
cd ~/amr_dev/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install --packages-up-to amr_description
source install/setup.bash
```

出現缺少套件的錯誤時，先安裝相依套件，再重新編譯：

```bash
sudo apt-get update
rosdep update
rosdep install --from-paths src/amr_description --ignore-src -r -y
```

## 執行

預設顯示 nurse 版本：

```bash
ros2 launch amr_description display.launch.py
```

如果你的車是 base 版本（沒有上層櫃體），要加上 `variant:=base`：

```bash
ros2 launch amr_description display.launch.py variant:=base
```

| 參數 | 預設值 | 說明 |
|---|---|---|
| `variant` | `nurse` | `base` 或 `nurse`，請選和你的車相同的版本 |
| `rviz` | `true` | 設成 `false` 只發布 TF 和 `/robot_description`，不開 RViz |

和驅動一起使用時，在另一個終端機執行，不用開 RViz。依你的車選一個指令：

```bash
# nurse（預設）
ros2 launch amr_description display.launch.py rviz:=false

# base
ros2 launch amr_description display.launch.py variant:=base rviz:=false
```

所有程式要在同一個 `ROS_DOMAIN_ID`，container 已經設成 99。

### 確認 TF

launch 保持執行，開另一個終端機：

```bash
ros2 run tf2_ros tf2_echo base_link front_laser
```

`Translation` 應該是 `[0.200, -0.160, 0.145]`。

### 用 RViz 看感測器資料

照各驅動的 README 啟動 LiDAR、相機和 micro-ROS Agent，再把 RViz 的 **Fixed Frame** 設成 `base_link`，加入下面的 topic：

| 資料 | Topic | Frame | 驅動 |
|---|---|---|---|
| 前 LiDAR | `/front_scan_ori` | `front_laser` | [sllidar_ros2](https://github.com/adata-ai/sllidar_ros2) |
| 後 LiDAR | `/rear_scan_ori` | `rear_laser` | [sllidar_ros2](https://github.com/adata-ai/sllidar_ros2) |
| 前相機點雲 | `/front_stereo_camera/depth/color/points` | 接在 `front_stereo_camera_link` 下 | [realsense-ros](https://github.com/adata-ai/realsense-ros) |
| 後相機點雲 | `/rear_stereo_camera/depth/color/points` | 接在 `rear_stereo_camera_link` 下 | [realsense-ros](https://github.com/adata-ai/realsense-ros) |
| 超音波（前、左、後、右） | `/ultrasound_1`～`/ultrasound_4` | `ultrasound_1`～`ultrasound_4` | [micro_ros](https://github.com/adata-ai/micro_ros) |

## Frame

`base_link` 是兩顆驅動輪輪軸的中心，離地 0.075 m。x 朝前、y 朝左、z 朝上。下表是相對 `base_link` 的位置，單位公尺：

| Frame | x | y | z | 方向 |
|---|---|---|---|---|
| `base_footprint` | 0 | 0 | -0.075 | 地面 |
| `front_laser` | 0.200 | -0.160 | 0.145 | 倒裝，yaw 135° |
| `rear_laser` | -0.200 | 0.160 | 0.145 | 倒裝，yaw -45° |
| `front_stereo_camera_link` | 0.250 | 0 | 0.195 | 朝前 |
| `rear_stereo_camera_link` | -0.250 | 0 | 0.195 | 朝後 |
| `top_stereo_camera_link`（只有 nurse） | 0.0807 | 0.0175 | 1.3120 | 朝前 |
| `ultrasound_1` | 0.250 | 0 | 0.065 | 朝前 |
| `ultrasound_2` | 0.1235 | 0.210 | -0.010 | 朝左 |
| `ultrasound_3` | -0.250 | 0 | -0.010 | 朝後 |
| `ultrasound_4` | 0.1235 | -0.210 | -0.010 | 朝右 |

### 相機 frame 的原點

`camera_link` 照 `realsense2_description` 的定義，是**左紅外線鏡頭**（深度的原點），不是彩色鏡頭，在機身中心左方 17.5 mm。

- 上層相機照這個定義放。
- 前、後相機目前放在機身中心（y = 0），真正的原點可能往旁邊差 17.5 mm。需要這個精度時請自行校正。

## 檔案結構

| 路徑 | 內容 |
|---|---|
| `robots/` | 兩個版本的入口檔，launch 會讀這裡 |
| `urdf/amr50_base.xacro` | 底盤和底盤上的感測器，兩個版本共用 |
| `urdf/nurse_upper.xacro` | nurse 的櫃體、平板電腦和上層相機 |
| `urdf/common.xacro` | 共用的 macro 和顏色 |
| `meshes/` | 外觀模型 |
| `launch/`、`rviz/` | 顯示用的 launch 檔和 RViz 設定 |

要加裝自己的感測器或機構時，新增一個入口檔，引用原本的底盤，再加上自己的 link。這樣之後更新本 repo 不會衝突：

```xml
<?xml version="1.0"?>
<robot name="my_amr50" xmlns:xacro="http://ros.org/wiki/xacro">
  <xacro:include filename="$(find amr_description)/urdf/common.xacro" />
  <xacro:include filename="$(find amr_description)/urdf/amr50_base.xacro" />
  <xacro:frame name="my_sensor" xyz="0.10 0 0.30" />
</robot>
```

## 疑難排解

| 症狀 | 處理方式 |
|---|---|
| 編譯時找不到 `realsense2_description` | `realsense-ros` 沒有放在同一個 workspace，見[取得原始碼](#取得原始碼) |
| RViz 看不到車子 | 確認 **Fixed Frame** 是 `base_link` 或 `base_footprint`，而且 launch 還在執行 |
| 看得到車子，但沒有感測器資料 | 確認驅動已經啟動，而且 `ROS_DOMAIN_ID` 相同 |

## 已知限制

- 所有 joint 都是固定的，輪子不會轉，輔助輪也不會轉向。
- 沒有質量和慣量，不能直接用在物理模擬。
- 碰撞形狀是簡單的方塊，輪子沒有碰撞形狀。
- 本套件不發布 `odom` 到 `base_link` 的 TF。

## 授權

Copyright 2026 ADATA AI

Apache License 2.0，條款見 [LICENSE](LICENSE)。第三方模型的來源和授權見 [NOTICE.md](NOTICE.md)。

本軟體依授權條款以「現狀」提供，不附帶任何擔保。用在實際的機器人上之前，請自行評估並測試安全性。
