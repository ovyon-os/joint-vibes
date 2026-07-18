use anyhow::Result;
use serde::Deserialize;
use std::path::Path;

#[derive(Debug, Clone, Deserialize)]
pub struct BridgeConfig {
    pub robot_id: String,
    pub mqtt_broker: String,
    pub mqtt_port: u16,
    pub ros_domain_id: u8,
    pub telemetry_interval_sec: u64,
}

impl Default for BridgeConfig {
    fn default() -> Self {
        Self {
            robot_id: "joint_vibes_001".into(),
            mqtt_broker: "localhost".into(),
            mqtt_port: 1883,
            ros_domain_id: 42,
            telemetry_interval_sec: 5,
        }
    }
}

impl BridgeConfig {
    pub fn load() -> Result<Self> {
        let config_path = Path::new("config.toml");
        if config_path.exists() {
            let content = std::fs::read_to_string(config_path)?;
            Ok(toml::from_str(&content)?)
        } else {
            Ok(Self::default())
        }
    }

    pub fn control_topic(&self) -> String {
        format!("ovyon/control/robot_{}/#", self.robot_id)
    }

    pub fn telemetry_topic(&self) -> String {
        format!("ovyon/devices/robot_{}", self.robot_id)
    }
}
