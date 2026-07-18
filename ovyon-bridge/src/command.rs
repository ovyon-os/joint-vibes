use crate::config::AppConfig;
use serde::Deserialize;
use std::sync::Arc;

#[derive(Debug, Deserialize)]
pub struct GoToCommand {
    pub room: Option<String>,
    pub x: Option<f64>,
    pub y: Option<f64>,
    pub heading: Option<f64>,
}

#[derive(Debug, Deserialize)]
pub struct PatrolCommand {
    pub mode: String,
    pub interval_min: Option<u32>,
}

#[derive(Debug, Deserialize)]
pub struct SpeakCommand {
    pub message: String,
    pub lang: Option<String>,
}

pub enum RobotCommand {
    GoTo(GoToCommand),
    Patrol(PatrolCommand),
    Dock,
    Speak(SpeakCommand),
    SetMode(String),
    Unknown(String),
}

pub struct CommandHandler {
    config: Arc<AppConfig>,
}

impl CommandHandler {
    pub fn new(config: Arc<AppConfig>) -> Self {
        Self { config }
    }

    pub async fn process(&mut self, topic: &str, payload: &str) {
        let command = self.parse(topic, payload);
        match command {
            RobotCommand::GoTo(cmd) => {
                let target = cmd.room.clone().unwrap_or(format!("({}, {})", cmd.x.unwrap_or(0.0), cmd.y.unwrap_or(0.0)));
                tracing::info!("CMD goto -> {target}");
            }
            RobotCommand::Patrol(cmd) => {
                tracing::info!("CMD patrol -> mode={}, interval={:?}min", cmd.mode, cmd.interval_min);
            }
            RobotCommand::Dock => {
                tracing::info!("CMD dock -> return to base");
            }
            RobotCommand::Speak(cmd) => {
                tracing::info!("CMD speak -> \"{}\" (lang: {})", cmd.message, cmd.lang.as_deref().unwrap_or("fr"));
            }
            RobotCommand::SetMode(mode) => {
                tracing::info!("CMD set_mode -> {mode}");
            }
            RobotCommand::Unknown(raw) => {
                tracing::warn!("Unknown command on {topic}: {raw}");
            }
        }
    }

    fn parse(&self, topic: &str, payload: &str) -> RobotCommand {
        let cmd_type = topic.rsplit('/').next().unwrap_or("unknown");
        match cmd_type {
            "goto" => {
                serde_json::from_str::<GoToCommand>(payload)
                    .map(RobotCommand::GoTo)
                    .unwrap_or_else(|_| RobotCommand::Unknown(payload.to_string()))
            }
            "patrol" => {
                serde_json::from_str::<PatrolCommand>(payload)
                    .map(RobotCommand::Patrol)
                    .unwrap_or_else(|_| RobotCommand::Unknown(payload.to_string()))
            }
            "dock" => RobotCommand::Dock,
            "speak" => {
                serde_json::from_str::<SpeakCommand>(payload)
                    .map(RobotCommand::Speak)
                    .unwrap_or_else(|_| RobotCommand::Unknown(payload.to_string()))
            }
            "set_mode" => RobotCommand::SetMode(payload.trim_matches('"').to_string()),
            _ => RobotCommand::Unknown(payload.to_string()),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn test_config() -> Arc<AppConfig> {
        Arc::new(AppConfig::load("development").expect("development config"))
    }

    #[tokio::test]
    async fn test_goto_command() {
        let cfg = test_config();
        let mut handler = CommandHandler::new(cfg);
        handler
            .process("ovyon/control/robot_dev/goto", r#"{"room":"salon"}"#)
            .await;
    }

    #[tokio::test]
    async fn test_unknown_command() {
        let cfg = test_config();
        let mut handler = CommandHandler::new(cfg);
        handler.process("ovyon/control/robot_dev/unknown", "{}").await;
    }
}
