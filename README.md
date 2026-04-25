# DSAI 490 Assignment 1

Representation learning with Autoencoders (AE) and Variational Autoencoders (VAE) on the Medical MNIST dataset.

## Recommended workflow

- Use a Kaggle notebook for training and GPU-backed experiments.
- Keep this repository as the clean submission codebase.
- Mirror final plots and observations from Kaggle into the report and demo.

## Project layout

```text
data/
  raw/
  processed/
models/
notebooks/
scripts/
src/
  assignment1/
    config.py
    data.py
    trainers.py
    visualization.py
    models/
      autoencoder.py
      vae.py
tests/
scripts/
  run_training.py
```

## Dataset expectations

This project assumes the extracted Medical MNIST dataset follows a directory structure like:

```text
Medical MNIST/
  AbdominalCT/
  BreastMRI/
  CXR/
  ChestCT/
  Hand/
  HeadCT/
```

Each class directory should contain the original image files from Kaggle. The pipeline reads images directly from folders with `tf.data`; it does not rely on `.csv` or `.npz` exports.

## Kaggle usage

1. Add the Kaggle Medical MNIST dataset to your notebook.
2. Copy this repository into the notebook environment or upload it as a Kaggle dataset.
3. Point the notebook to the extracted dataset root.
4. Save trained weights and exported figures under `models/`.
4. Train AE and VAE, then export plots and sample outputs.

## Notes

- The assignment PDF requires `tf.data`, so the data pipeline is built with native TensorFlow dataset utilities.
- The repository structure has been aligned with the course code conventions: modular source files, notebook separation, `data/` folders, `models/`, `tests/`, and a standard `requirements.txt`.
