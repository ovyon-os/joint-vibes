mod config;
mod mqtt_client;
mod command;
mod telemetry;

use crate::config::BridgeConfig;
use crate::mqtt_client::{connect, MqttMessage};
use crate::command::CommandHandler;
use crate::telemetry::TelemetryPublisher;
use std::sync::Arc;
use tokio::sync::mpsc;
use tokio::signal;
use tracing_subscriber::EnvFilter;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    tracing_subscriber::fmt()
        .with_env_filter(
            EnvFilter::builder()
                .with_default_directive("ovyon_bridge=info".parse()?)
                .from_env_lossy(),
        )
        .init();

    let config = Arc::new(BridgeConfig::load()?);
    let (mqtt_tx, mut mqtt_rx) = mpsc::channel::<MqttMessage>(256);
    let (cmd_tx, mut cmd_rx) = mpsc::channel::<MqttMessage>(64);

    let mqtt = connect(config.clone(), mqtt_tx.clone()).await?;
    let telemetry = TelemetryPublisher::new(config.clone(), mqtt.clone());

    let mut handler = CommandHandler::new(config.clone());

    tracing::info!(
        "OVYON Bridge started — robot: {} | broker: {}:{}",
        config.robot_id,
        config.mqtt_broker,
        config.mqtt_port
    );

    loop {
        tokio::select! {
            Some(msg) = mqtt_rx.recv() => {
                match msg {
                    MqttMessage::Command { topic, payload } => {
                        handler.process(&topic, &payload).await;
                    }
                    MqttMessage::Connected => {
                        tracing::info!("Connected to MQTT broker");
                    }
                    MqttMessage::Disconnected => {
                        tracing::warn!("Disconnected from MQTT broker");
                    }
                }
            }
            _ = signal::ctrl_c() => {
                tracing::info!("Shutting down...");
                break;
            }
        }
    }

    Ok(())
}
