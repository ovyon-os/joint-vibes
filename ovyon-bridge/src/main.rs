mod config;
mod mqtt_client;

use crate::config::BridgeConfig;
use crate::mqtt_client::{connect, MqttMessage};
use std::sync::Arc;
use tokio::sync::mpsc;
use tracing_subscriber::EnvFilter;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    tracing_subscriber::fmt()
        .with_env_filter(EnvFilter::from_default_env()
            .add_directive("ovyon_bridge=info".parse()?))
        .init();

    let config = Arc::new(BridgeConfig::default());
    let (tx, mut rx) = mpsc::channel::<MqttMessage>(256);

    let mqtt = connect(config.clone(), tx.clone()).await?;
    tracing::info!("OVYON Bridge started for robot: {}", config.robot_id);

    while let Some(msg) = rx.recv().await {
        match msg {
            MqttMessage::Command { topic, payload } => {
                tracing::debug!("MQTT <- {topic}: {payload}");
            }
            MqttMessage::Connected => {
                tracing::info!("Connected to OVYON MQTT broker");
            }
            MqttMessage::Disconnected => {
                tracing::warn!("Disconnected from OVYON MQTT broker");
            }
        }
    }

    Ok(())
}
