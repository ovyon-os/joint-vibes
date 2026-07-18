use crate::config::AppConfig;
use anyhow::Result;
use rumqttc::{AsyncClient, Event, MqttOptions, Packet, QoS};
use std::sync::Arc;
use tokio::sync::mpsc;

pub enum MqttMessage {
    Command { topic: String, payload: String },
    Connected,
    Disconnected,
}

pub async fn connect(
    config: Arc<AppConfig>,
    tx: mpsc::Sender<MqttMessage>,
) -> Result<AsyncClient> {
    let mut mqtt_opts = MqttOptions::new(
        &config.robot.robot_id,
        &config.network.mqtt_broker,
        config.network.mqtt_port,
    );
    mqtt_opts.set_keep_alive(std::time::Duration::from_secs(
        config.network.mqtt_keepalive_sec as u64,
    ));

    if config.network.mqtt_use_tls {
        mqtt_opts.set_transport(rumqttc::Transport::Tls(rumqttc::TlsConfiguration::default()));
    }

    let (client, mut event_loop) = AsyncClient::new(mqtt_opts, 100);

    client
        .subscribe(&config.control_topic(), QoS::AtMostOnce)
        .await?;

    let _tx = tx.clone();
    tokio::spawn(async move {
        loop {
            match event_loop.poll().await {
                Ok(Event::Incoming(Packet::Publish(publish))) => {
                    let payload = String::from_utf8_lossy(&publish.payload).to_string();
                    let msg = MqttMessage::Command {
                        topic: publish.topic.to_string(),
                        payload,
                    };
                    let _ = _tx.send(msg).await;
                }
                Ok(Event::Incoming(Packet::ConnAck(_))) => {
                    let _ = _tx.send(MqttMessage::Connected).await;
                }
                Ok(Event::Incoming(Packet::Disconnect(_))) => {
                    let _ = _tx.send(MqttMessage::Disconnected).await;
                }
                Ok(_) => {}
                Err(e) => {
                    tracing::error!("MQTT error: {e}");
                    tokio::time::sleep(std::time::Duration::from_secs(5)).await;
                }
            }
        }
    });

    Ok(client)
}
