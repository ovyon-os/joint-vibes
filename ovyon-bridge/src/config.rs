use anyhow::Result;
use serde::Deserialize;
use std::path::Path;

#[derive(Debug, Clone, Deserialize)]
pub struct RobotConfig {
    pub robot_id: String,
    pub serial_number: String,
    pub hardware_revision: String,
    pub ros_domain_id: u8,
}

#[derive(Debug, Clone, Deserialize)]
pub struct NetworkConfig {
    pub wifi_ssid: String,
    pub wifi_country: String,
    pub mqtt_broker: String,
    pub mqtt_port: u16,
    pub mqtt_use_tls: bool,
    pub mqtt_keepalive_sec: u16,
    pub ntp_server: String,
}

#[derive(Debug, Clone, Deserialize)]
pub struct BridgeConfig {
    pub telemetry_interval_sec: u64,
    pub command_timeout_sec: u64,
    pub max_reconnect_attempts: u32,
}

#[derive(Debug, Clone, Deserialize)]
pub struct Room {
    pub name: String,
    pub x: f64,
    pub y: f64,
    pub heading: f64,
}

#[derive(Debug, Clone, Deserialize)]
pub struct NavigationConfig {
    pub rooms: Vec<Room>,
    pub map_file: String,
    pub nav2_params: String,
}

#[derive(Debug, Clone, Deserialize)]
pub struct AiConfig {
    pub vision_url: String,
    pub audio_url: String,
    pub vlm_url: String,
    pub confidence_threshold: f32,
}

#[derive(Debug, Clone, Deserialize)]
pub struct FirmwareConfig {
    pub wheel_radius_m: f32,
    pub wheel_base_m: f32,
    pub ticks_per_rev: u32,
    pub pid_kp: f32,
    pub pid_ki: f32,
    pub pid_kd: f32,
    pub max_rpm: f32,
}

#[derive(Debug, Clone, Deserialize)]
pub struct OtaConfig {
    pub enabled: bool,
    pub registry_url: String,
    pub check_interval_min: u32,
    pub channel: String,
}

#[derive(Debug, Clone, Deserialize)]
pub struct TelemetryConfig {
    pub beta_upload_enabled: bool,
    pub upload_endpoint: String,
    pub sample_interval_sec: u32,
    pub include_camera_preview: bool,
}

#[derive(Debug, Clone, Deserialize)]
pub struct SafetyConfig {
    pub max_linear_speed: f32,
    pub max_angular_speed: f32,
    pub collision_stop_delay_ms: u32,
    pub low_battery_threshold: f32,
    pub critical_battery_threshold: f32,
}

#[derive(Debug, Clone, Deserialize)]
pub struct AppConfig {
    pub robot: RobotConfig,
    pub network: NetworkConfig,
    pub bridge: BridgeConfig,
    pub navigation: NavigationConfig,
    pub ai: AiConfig,
    pub firmware: FirmwareConfig,
    pub ota: OtaConfig,
    pub telemetry: TelemetryConfig,
    pub safety: SafetyConfig,
}

impl AppConfig {
    pub fn load(env: &str) -> Result<Self> {
        let config_path = std::env::var("OVYON_CONFIG")
            .map(PathBuf::from)
            .unwrap_or_else(|_| {
                let base = Path::new(env!("CARGO_MANIFEST_DIR")).parent().unwrap();
                base.join("config").join(format!("{}.toml", env))
            });

        let content = std::fs::read_to_string(&config_path)?;
        Ok(toml::from_str(&content)?)
    }

    pub fn control_topic(&self) -> String {
        format!("ovyon/control/robot_{}/#", self.robot.robot_id)
    }

    pub fn telemetry_topic(&self) -> String {
        format!("ovyon/devices/robot_{}", self.robot.robot_id)
    }
}

use std::path::PathBuf;
