mod config;
mod mqtt_client;
mod command;
mod telemetry;

use crate::config::AppConfig;
use crate::mqtt_client::{connect, MqttMessage};
use crate::command::CommandHandler;
use crate::telemetry::TelemetryPublisher;
use std::sync::Arc;
use tokio::sync::mpsc;
use tokio::signal;
use tracing_subscriber::EnvFilter;
use clap::Parser;

#[derive(Parser, Debug)]
#[command(name = "ovyon-bridge", about = "MQTT to ROS 2 bridge for JOINT VIBES")]
struct Cli {
    #[arg(short, long, default_value = "production")]
    env: String,

    #[arg(short, long)]
    config: Option<String>,
}

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    tracing_subscriber::fmt()
        .with_env_filter(
            EnvFilter::builder()
                .with_default_directive("ovyon_bridge=info".parse()?)
                .from_env_lossy(),
        )
        .init();

    let cli = Cli::parse();
    if let Some(path) = cli.config {
        std::env::set_var("OVYON_CONFIG", path);
    }
    std::env::set_var("OVYON_ENV", &cli.env);

    let config = Arc::new(AppConfig::load(&cli.env)?);
    let (mqtt_tx, mut mqtt_rx) = mpsc::channel::<MqttMessage>(256);

    let mqtt = connect(config.clone(), mqtt_tx.clone()).await?;
    let telemetry = TelemetryPublisher::new(config.clone(), mqtt.clone());
    let mut handler = CommandHandler::new(config.clone());

    tracing::info!(
        "OVYON Bridge started — robot: {} | serial: {} | broker: {}:{}",
        config.robot.robot_id,
        config.robot.serial_number,
        config.network.mqtt_broker,
        config.network.mqtt_port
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
