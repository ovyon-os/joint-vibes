import os
import json
import logging
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict, Any

import numpy as np
import torch
from torch.utils.data import Dataset

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("lerobot")


@dataclass
class Demonstration:
    image: np.ndarray
    room: str
    command: str
    action: np.ndarray
    timestamp: float


class RoomDemonstrationDataset(Dataset):
    """Dataset de démonstrations enregistrées par l'utilisateur via l'application OVYON."""

    def __init__(self, data_dir: str, transform=None):
        self.data_dir = Path(data_dir)
        self.transform = transform
        self.samples: List[Path] = []

        if self.data_dir.exists():
            for p in sorted(self.data_dir.glob("*.npz")):
                self.samples.append(p)

        logger.info(f"Loaded {len(self.samples)} demonstrations from {data_dir}")

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        data = np.load(self.samples[idx], allow_pickle=True)
        image = data["image"]
        action = torch.tensor(data["action"], dtype=torch.float32)
        command = data["command"].item()
        room = data["room"].item()

        if self.transform:
            image = self.transform(image)

        return {
            "image": torch.tensor(image, dtype=torch.float32).permute(2, 0, 1) / 255.0,
            "command": command,
            "room": room,
            "action": action,
        }


class ImitationPolicy(torch.nn.Module):
    """Politique simple CNN + MLP pour imiter les actions de navigation."""

    def __init__(self, action_dim: int = 2):
        super().__init__()
        self.encoder = torch.nn.Sequential(
            torch.nn.Conv2d(3, 32, kernel_size=3, stride=2, padding=1),
            torch.nn.ReLU(),
            torch.nn.Conv2d(32, 64, kernel_size=3, stride=2, padding=1),
            torch.nn.ReLU(),
            torch.nn.Conv2d(64, 128, kernel_size=3, stride=2, padding=1),
            torch.nn.ReLU(),
            torch.nn.AdaptiveAvgPool2d((1, 1)),
            torch.nn.Flatten(),
        )
        self.head = torch.nn.Sequential(
            torch.nn.Linear(128 + 16, 256),
            torch.nn.ReLU(),
            torch.nn.Linear(256, action_dim),
            torch.nn.Tanh(),
        )

    def forward(self, image, command_embedding):
        x = self.encoder(image)
        x = torch.cat([x, command_embedding], dim=-1)
        return self.head(x)


class CommandEmbedder:
    """Encodage one-hot basique des commandes textuelles."""

    VOCAB = {
        "va au salon": 0,
        "va à la cuisine": 1,
        "va à la chambre": 2,
        "va à la buanderie": 3,
        "patrouille": 4,
        "retourne à la base": 5,
    }

    def __init__(self):
        self.dim = len(self.VOCAB)

    def encode(self, command: str) -> torch.Tensor:
        idx = self.VOCAB.get(command.lower(), 0)
        vec = torch.zeros(self.dim)
        vec[idx] = 1.0
        return vec


def train(data_dir: str, epochs: int = 20, batch_size: int = 8, lr: float = 1e-4, output_dir: str = "models"):
    logger.info("Starting imitation learning training")
    dataset = RoomDemonstrationDataset(data_dir)
    if len(dataset) == 0:
        logger.warning("No demonstrations found, training skipped")
        return

    dataloader = torch.utils.data.DataLoader(dataset, batch_size=batch_size, shuffle=True)
    embedder = CommandEmbedder()
    model = ImitationPolicy(action_dim=2)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    criterion = torch.nn.MSELoss()

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for epoch in range(epochs):
        total_loss = 0.0
        for batch in dataloader:
            images = batch["image"]
            actions = batch["action"]

            cmd_embeddings = torch.stack([embedder.encode(c) for c in batch["command"]])

            optimizer.zero_grad()
            pred = model(images, cmd_embeddings)
            loss = criterion(pred, actions)
            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        avg_loss = total_loss / len(dataloader)
        logger.info(f"Epoch {epoch + 1}/{epochs} — loss: {avg_loss:.6f}")

    torch.save(model.state_dict(), output_path / "imitation_policy.pt")
    (output_path / "command_vocab.json").write_text(json.dumps(embedder.VOCAB))
    logger.info(f"Model saved to {output_path / 'imitation_policy.pt'}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="/data/demos")
    parser.add_argument("--epochs", type=int, default=20)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--lr", type=float, default=1e-4)
    parser.add_argument("--output-dir", default="/models")
    args = parser.parse_args()

    train(args.data_dir, args.epochs, args.batch_size, args.lr, args.output_dir)
