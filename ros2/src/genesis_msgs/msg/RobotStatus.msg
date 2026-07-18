# Battery
float32 battery_percent
bool charging

# System
float32 cpu_temp_c
float32 gpu_temp_c
string state  # idle, navigating, patrolling, docking, charging, error

# Pose
float32 pos_x
float32 pos_y
float32 heading_deg
string current_room

# Connectivity
bool ovyon_connected
float32 wifi_signal_dbm
