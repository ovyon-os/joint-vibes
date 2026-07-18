use crate::config::BridgeConfig;
use rumqttc::AsyncClient;
use rumqttc::QoS;
use serde::Serialize;
use std::sync::Arc;

#[derive(Debug, Serialize)]
pub struct PositionTelemetry {
    pub room: String,
    pub x: f64,
    pub y: f64,
    pub heading: f64,
}

#[derive(Debug, Serialize)]
pub struct BatteryTelemetry {
    pub percent: f64,
    pub charging: bool,
}

#[derive(Debug, Serialize)]
pub struct StatusTelemetry {
    pub state: String,
    pub task: String,
}

#[derive(Debug, Serialize)]
pub struct AlertTelemetry {
    #[serde(rename = "type")]
    pub alert_type: String,
    pub description: String,
    pub confidence: f64,
}

pub struct TelemetryPublisher {
    config: Arc<BridgeConfig>,
    client: AsyncClient,
}

impl TelemetryPublisher {
    pub fn new(config: Arc<BridgeConfig>, client: AsyncClient) -> Self {
        Self { config, client }
    }

    pub async fn publish_position(&self, room: &str, x: f64, y: f64, heading: f64) {
        self.publish("position", &PositionTelemetry { room: room.into(), x, y, heading }).await;
    }

    pub async fn publish_battery(&self, percent: f64, charging: bool) {
        self.publish("battery", &BatteryTelemetry { percent, charging }).await;
    }

    pub async fn publish_status(&self, state: &str, task: &str) {
        self.publish("status", &StatusTelemetry { state: state.into(), task: task.into() }).await;
    }

    pub async fn publish_alert(&self, alert_type: &str, description: &str, confidence: f64) {
        self.publish("alert", &AlertTelemetry { alert_type: alert_type.into(), description: description.into(), confidence }).await;
    }

    async fn publish<T: Serialize>(&self, sub_topic: &str, payload: &T) {
        let topic = format!("{}/{}", self.config.telemetry_topic(), sub_topic);
        let json = serde_json::to_string(payload).unwrap_or_default();
        let _ = self.client.publish(&topic, QoS::AtMostOnce, false, json.as_bytes()).await;
    }
}
