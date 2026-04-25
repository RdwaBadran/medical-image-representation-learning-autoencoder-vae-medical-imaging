"""Basic tests for lightweight configuration behavior."""

from pathlib import Path

from assignment1.config import DatasetConfig, TrainingConfig


def test_dataset_config_defaults() -> None:
    """Dataset config should expose stable defaults for the pipeline."""

    config = DatasetConfig(data_dir=Path("data/raw"))

    assert config.image_size == (64, 64)
    assert config.batch_size == 128
    assert config.validation_split == 0.2


def test_training_config_defaults() -> None:
    """Training config should save artifacts under the models directory."""

    config = TrainingConfig()

    assert config.latent_dim == 16
    assert config.artifact_dir == Path("models")
