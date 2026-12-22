# Legacy maintenance

## Scope

This repository retains its TensorFlow implementation. Maintenance changes must preserve TensorFlow 1.x custom-op compatibility and be validated on the target NVIDIA hardware.

## Known-good legacy environment

The pinned NGC 20.10 image is the reference environment for Docker users. Its public image configuration identifies the following versions:

| Component | Version |
| --- | --- |
| Python | 3.6 |
| TensorFlow | NVIDIA build 1.15.4 |
| CUDA | 11.1.0.024 |
| cuDNN | 8.0.4.30 |
| NVIDIA driver | 455.23 or newer |
| Base image | `nvcr.io/nvidia/tensorflow:20.10-tf1-py3@sha256:9206ed88af83ca5dd4ba6bd95cf6aff6f8432ce98699aa43c216222747dc4500` |

The base image is pinned by digest and the Python packages are pinned in `requirements.txt`. The broader versions in the README describe the original paper environment; this table records the actual Docker baseline.

## Smoke tests

Run the CPU-only checks from the repository root:

```bash
python -m pip install --no-cache-dir --requirement requirements.txt
python -m pip check
python -m compileall -q calc_metrics.py dataset_tool.py dnnlib generate.py metrics projector.py style_mixing.py train.py training tests
python -m unittest discover -s tests -v
```

CI runs these checks with Python 3.6.15. The tests cover utility functions and seed-range parsing in the generation CLIs. TensorFlow imports are stubbed for parser tests, so these checks do not execute custom CUDA ops, train a network, or validate image accuracy.

## GPU validation

After changing runtime code or dependencies, also run these checks on the target GPU host:

```bash
python -c "import tensorflow as tf; print(tf.__version__)"
python train.py --outdir=/tmp/stylegan2-ada-training --gpus=1 --data=/path/to/dataset --dry-run
python generate.py --outdir=/tmp/stylegan2-ada-output --trunc=1 --seeds=85 --network=/path/to/network.pkl
```

Use a representative dataset and a known network pickle for the generation check.

## Dependency audits

The **Dependency audit** workflow runs weekly and on demand. It uploads a JSON `pip-audit` report as a workflow artifact. The audit is intentionally non-blocking because a fixed release may not support Python 3.6 or TensorFlow 1.x; review the report before distributing the image or exposing it to untrusted networks.

To run the same audit locally:

```bash
python -m pip install pip-audit==2.7.3
pip-audit --no-deps --disable-pip --progress-spinner off --requirement requirements.txt
```

Do not upgrade a package solely to clear an audit finding. Check TensorFlow and Python compatibility first, then run the smoke tests and GPU validation above.
