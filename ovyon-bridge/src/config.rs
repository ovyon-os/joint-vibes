use serde::Deserialize;

#[derive(Debug, Clone, Deserialize)]
pub struct BridgeConfig {
    pub robot_id: String,
    pub mqtt_broker: String,
    pub mqtt_port: u16,
    pub ros_domain_id: u8,
}

impl Default for BridgeConfig {
    fn default() -> Self {
        Self {
            robot_id: "joint_vibes_001".into(),
            mqtt_broker: "localhost".into(),
            mqtt_port: 1883,
            ros_domain_id: 42,
        }
    }
}

impl BridgeConfig {
    pub fn control_topic(&self) -> String {
        format!("ovyon/control/robot_{}/#", self.robot_id)
    }

    pub fn telemetry_topic(&self) -> String {
        format!("ovyon/devices/robot_{}", self.robot_id)
    }
}
