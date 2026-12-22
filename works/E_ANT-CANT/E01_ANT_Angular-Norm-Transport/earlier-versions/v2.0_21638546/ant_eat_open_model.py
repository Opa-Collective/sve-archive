#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANT Open-Box Digestion Experiment
=================================

One-file experiment that downloads one serious open-weight language model,
opens every parameter tensor, samples behavioural and activation geometry,
builds reusable ANT trail decompositions for every Linear layer, benchmarks
multiple rate-distortion budgets, and writes a complete result matrix/report.

Default teacher:
    Qwen/Qwen2.5-3B-Instruct

Recommended clean environment on Apple Silicon:
    python -m venv .venv-ant
    source .venv-ant/bin/activate
    pip install --upgrade pip
    pip install 'numpy<2' torch torchvision transformers accelerate \
        datasets safetensors huggingface_hub pandas psutil matplotlib

Typical full run on a Mac M3:
    PYTORCH_ENABLE_MPS_FALLBACK=1 python ant_eat_open_model.py \
        --output-dir ant_qwen3b_report \
        --device mps \
        --rank-ratios 0.05 0.10 0.20 \
        --rank-cap 256 \
        --candidate-rank-multiplier 1.5 \
        --calibration-candidates 48 \
        --calibration-select 12 \
        --geometry-vectors-per-layer 32 \
        --eval-tokens 4096 \
        --save-digest

The script deliberately separates:
  * complete structural ingestion of every tensor;
  * geometry sampling for every Linear layer;
  * deployable factorized ANT runtime for Linear layers;
  * direct quantization accounting for embeddings, norms, biases, and buffers;
  * local structural fidelity from end-to-end behavioural fidelity.

It does not claim that a low-rank factorization is lossless. "All weights are
 eaten" means every unique tensor is inventoried and assigned a codec, while
 every Linear matrix is decomposed and its unexplained residual is measured.
Optional residual codecs can preserve more of the unexplained remainder.

Alternatively:
mamba create -n ant python=3.11 -y
mamba activate ant
pip install -i https://pypi.org/simple/ "numpy<2" torch torchvision transformers accelerate datasets safetensors huggingface_hub pandas psutil matplotlib scikit-learn tabulate gguf scipy

PYTORCH_ENABLE_MPS_FALLBACK=1 python ant_eat_open_model.py \
        --output-dir ant_qwen3b_report \
        --device mps \
        --rank-ratios 0.05 0.10 0.20 \
        --rank-cap 256 \
        --candidate-rank-multiplier 1.5 \
        --calibration-candidates 48 \
        --calibration-select 12 \
        --geometry-vectors-per-layer 32 \
        --eval-tokens 4096 \
        --save-digest
"""

from __future__ import annotations

import argparse
import contextlib
import csv
import dataclasses
import gc
import hashlib
import html
import importlib
import io
import json
import math
import os
import platform
import random
import shutil
import statistics
import subprocess
import sys
import time
import traceback
from collections import OrderedDict, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, MutableMapping, Optional, Sequence

os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")


# -----------------------------------------------------------------------------
# Lazy third-party imports and environment checks
# -----------------------------------------------------------------------------


def require_module(name: str, install_hint: str | None = None) -> Any:
    try:
        return importlib.import_module(name)
    except Exception as exc:  # pragma: no cover - user environment dependent
        hint = install_hint or name
        raise RuntimeError(
            f"Missing or broken dependency '{name}'. Install/repair it with:\n"
            f"  pip install --upgrade {hint}\nOriginal error: {exc}"
        ) from exc


def load_third_party(full: bool = True) -> dict[str, Any]:
    np = require_module("numpy", "'numpy<2'")
    # Old PyTorch wheels compiled against NumPy 1.x often fail with NumPy 2.x.
    major = int(str(np.__version__).split(".")[0])
    if major >= 2:
        print(
            "WARNING: NumPy >=2 detected. If torch/torchvision reports _ARRAY_API "
            "or multiarray import errors, install numpy<2 in a clean environment.",
            file=sys.stderr,
        )
    torch = require_module("torch", "torch")
    out = {"np": np, "torch": torch}
    if full:
        out["transformers"] = require_module("transformers", "transformers>=4.45 accelerate")
        out["pd"] = require_module("pandas", "pandas")
        out["psutil"] = require_module("psutil", "psutil")
    return out


TP: dict[str, Any] = {}


def npmod() -> Any:
    return TP["np"]


def torchmod() -> Any:
    return TP["torch"]


def pdmod() -> Any:
    return TP["pd"]


# -----------------------------------------------------------------------------
# General utilities
# -----------------------------------------------------------------------------


def utc_now() -> str:
    import datetime as _dt

    return _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")


def slugify(text: str) -> str:
    safe = []
    for ch in text:
        if ch.isalnum() or ch in "-_.":
            safe.append(ch)
        else:
            safe.append("_")
    return "".join(safe).strip("_")[:220]


def set_seed(seed: int) -> None:
    random.seed(seed)
    np = npmod()
    np.random.seed(seed)
    torch = torchmod()
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def human_bytes(n: float | int) -> str:
    n = float(n)
    units = ["B", "KiB", "MiB", "GiB", "TiB"]
    idx = 0
    while n >= 1024.0 and idx < len(units) - 1:
        n /= 1024.0
        idx += 1
    return f"{n:.2f} {units[idx]}"


def json_default(value: Any) -> Any:
    if dataclasses.is_dataclass(value):
        return dataclasses.asdict(value)
    if isinstance(value, Path):
        return str(value)
    if hasattr(value, "item"):
        with contextlib.suppress(Exception):
            return value.item()
    if isinstance(value, set):
        return sorted(value)
    return str(value)


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def atomic_write_json(path: Path, obj: Any) -> None:
    atomic_write_text(path, json.dumps(obj, ensure_ascii=False, indent=2, default=json_default))


def append_jsonl(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False, default=json_default) + "\n")


def sha256_file(path: Path, chunk: int = 8 << 20) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            data = f.read(chunk)
            if not data:
                break
            h.update(data)
    return h.hexdigest()


def synchronize(device: str) -> None:
    torch = torchmod()
    if device.startswith("cuda") and torch.cuda.is_available():
        torch.cuda.synchronize()
    elif device == "mps" and hasattr(torch, "mps"):
        with contextlib.suppress(Exception):
            torch.mps.synchronize()


def clear_device_cache(device: str) -> None:
    torch = torchmod()
    gc.collect()
    if device.startswith("cuda") and torch.cuda.is_available():
        torch.cuda.empty_cache()
    elif device == "mps" and hasattr(torch, "mps"):
        with contextlib.suppress(Exception):
            torch.mps.empty_cache()


def choose_device(requested: str) -> str:
    torch = torchmod()
    if requested != "auto":
        if requested == "mps" and not (hasattr(torch.backends, "mps") and torch.backends.mps.is_available()):
            raise RuntimeError("--device mps requested, but torch.backends.mps.is_available() is false")
        if requested.startswith("cuda") and not torch.cuda.is_available():
            raise RuntimeError("CUDA requested but unavailable")
        return requested
    if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def choose_dtype(device: str, requested: str) -> Any:
    torch = torchmod()
    mapping = {"float32": torch.float32, "float16": torch.float16, "bfloat16": torch.bfloat16}
    if requested != "auto":
        return mapping[requested]
    if device == "mps":
        return torch.float16
    if device.startswith("cuda"):
        return torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    return torch.float32


def process_memory() -> dict[str, float]:
    psutil = TP["psutil"]
    proc = psutil.Process(os.getpid())
    rss = float(proc.memory_info().rss)
    out = {"rss_bytes": rss}
    torch = torchmod()
    if torch.cuda.is_available():
        out["cuda_allocated_bytes"] = float(torch.cuda.memory_allocated())
        out["cuda_reserved_bytes"] = float(torch.cuda.memory_reserved())
        out["cuda_max_allocated_bytes"] = float(torch.cuda.max_memory_allocated())
    if hasattr(torch, "mps"):
        with contextlib.suppress(Exception):
            out["mps_allocated_bytes"] = float(torch.mps.current_allocated_memory())
        with contextlib.suppress(Exception):
            out["mps_driver_allocated_bytes"] = float(torch.mps.driver_allocated_memory())
        with contextlib.suppress(Exception):
            out["mps_recommended_max_bytes"] = float(torch.mps.recommended_max_memory())
    return out


class EventLogger:
    def __init__(self, root: Path, verbose: bool = True) -> None:
        self.root = root
        self.verbose = verbose
        self.path = root / "events.jsonl"

    def emit(self, event: str, **payload: Any) -> None:
        row = {"time": utc_now(), "event": event, **payload}
        append_jsonl(self.path, row)
        if self.verbose:
            compact = " ".join(f"{k}={v}" for k, v in payload.items() if k not in {"traceback"})
            print(f"[{row['time']}] {event}: {compact}", flush=True)


class StageTimer:
    def __init__(self, logger: EventLogger, name: str, **meta: Any) -> None:
        self.logger = logger
        self.name = name
        self.meta = meta
        self.t0 = 0.0

    def __enter__(self) -> "StageTimer":
        self.t0 = time.perf_counter()
        self.logger.emit(self.name + "_start", **self.meta, **process_memory())
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        elapsed = time.perf_counter() - self.t0
        payload = {**self.meta, "seconds": elapsed, **process_memory()}
        if exc is not None:
            payload["error"] = repr(exc)
            payload["traceback"] = "".join(traceback.format_exception(exc_type, exc, tb))
            self.logger.emit(self.name + "_error", **payload)
        else:
            self.logger.emit(self.name + "_complete", **payload)


# -----------------------------------------------------------------------------
# Configuration and persistent data models
# -----------------------------------------------------------------------------


@dataclass
class ANTConfig:
    model_id: str = "Qwen/Qwen2.5-3B-Instruct"
    revision: str | None = None
    output_dir: str = "ant_open_model_report"
    cache_dir: str | None = None
    device: str = "auto"
    dtype: str = "auto"
    seed: int = 42
    trust_remote_code: bool = False
    low_cpu_mem_usage: bool = True

    calibration_candidates: int = 48
    calibration_select: int = 12
    calibration_seq_len: int = 192
    calibration_dataset: str = "wikitext"
    smart_sample_hidden_dim: int = 64
    uncertain_positions: int = 96

    geometry_vectors_per_layer: int = 32
    geometry_vectors_per_call: int = 4
    geometry_center: bool = True
    gradient_geometry: bool = True
    gradient_geometry_texts: int = 1
    gradient_geometry_seq_len: int = 64
    gradient_vectors_per_layer: int = 16

    rank_ratios: tuple[float, ...] = (0.05, 0.10, 0.20)
    rank_cap: int = 256
    candidate_rank_multiplier: float = 1.5
    svd_oversample: int = 16
    svd_power_iterations: int = 1
    exact_svd_max_elements: int = 2_000_000
    decomposition_chunk_rows: int = 4096
    trail_quant_bits: int = 8
    direct_quant_bits: tuple[int, ...] = (8, 4)
    runtime_direct_quant_bits: tuple[int, ...] = (8, 4)

    residual_policy: str = "none"  # none | sparse_int8 | dense_int8
    residual_density: float = 0.001
    residual_rowwise: bool = True

    eval_tokens: int = 4096
    eval_seq_len: int = 256
    eval_stride: int = 256
    generation_max_new_tokens: int = 96
    generation_repeats: int = 2
    benchmark_prompts: int = 8
    fidelity_topk: int = 64

    runtime_methods: tuple[str, ...] = ("svd", "geometry")
    save_digest: bool = True
    save_student_state: bool = False
    resume: bool = True
    verbose: bool = True
    self_test: bool = False

    @property
    def root(self) -> Path:
        return Path(self.output_dir).expanduser().resolve()


@dataclass
class TensorInventoryRow:
    name: str
    canonical_name: str
    aliases: list[str]
    shape: list[int]
    ndim: int
    numel: int
    dtype: str
    source_bytes: int
    trainable: bool
    module_name: str
    module_type: str
    tensor_role: str
    codec: str
    unique_storage: bool


@dataclass
class GeometrySummary:
    module_name: str
    vectors: int
    input_dim: int
    mean_norm: float
    std_norm: float
    effective_rank: float
    stable_rank: float
    spectral_entropy: float
    top1_variance_fraction: float
    top8_variance_fraction: float
    diagonal_condition_proxy: float
    mean_abs_cosine: float
    activation_bytes: int
    gradient_vectors: int
    mean_gradient_norm: float
    gradient_effective_rank: float
    fisher_trace_proxy: float


@dataclass
class LayerDigestSummary:
    module_name: str
    in_features: int
    out_features: int
    weight_numel: int
    weight_bytes: int
    decomposition: str
    candidate_rank: int
    rank_cap_hit: bool
    decomposition_seconds: float
    weight_frobenius: float
    candidate_energy_fraction: float
    geometry_vectors: int
    geometry_effective_rank: float | None
    factor_file: str
    failure: str | None = None


@dataclass
class VariantResult:
    variant: str
    method: str
    rank_ratio: float | None
    quant_bits: int | None
    residual_policy: str
    model_id: str
    source_parameter_bytes: int
    estimated_payload_bytes: int
    compression_vs_source: float
    theoretical_dense_macs: float
    theoretical_ant_macs: float
    theoretical_mac_ratio: float
    perplexity: float | None
    nll: float | None
    fidelity_kl: float | None
    fidelity_top1_agreement: float | None
    fidelity_logit_mse: float | None
    fidelity_cosine: float | None
    generation_tokens_per_second: float | None
    generation_seconds: float | None
    first_token_seconds: float | None
    peak_rss_bytes: float | None
    device_allocated_bytes: float | None
    mean_layer_probe_error: float | None
    mean_layer_activation_error: float | None
    notes: str = ""


# -----------------------------------------------------------------------------
# Unified ANT object: polar carriers, charts, spherical paths, Lie genomes,
# phasor/Fourier codecs, Sentinel and MDL. These primitives are intentionally
# independent from the Qwen-specific experiment and are exercised by self-tests.
# -----------------------------------------------------------------------------


@dataclass
class ANTObject:
    ant_type: str = "trail"
    anchor: Any | None = None
    direction: Any | None = None
    log_amplitude: Any | None = None
    chart_id: str | None = None
    sparse_coordinates: Any | None = None
    generator_ids: Any | None = None
    generator_amplitudes: Any | None = None
    generator_times: Any | None = None
    pheromone: float = 0.0
    reliability: float = 1.0
    provenance: str = ""
    residual: Any | None = None

    @staticmethod
    def polar(vector: Any, eps: float = 1e-12) -> tuple[Any, Any]:
        torch = torchmod()
        norm = vector.norm(dim=-1, keepdim=True).clamp_min(eps)
        return vector / norm, torch.log(norm)

    @staticmethod
    def from_polar(direction: Any, log_amplitude: Any) -> Any:
        torch = torchmod()
        return direction * torch.exp(log_amplitude)

    @staticmethod
    def tangent_projection(x: Any, v: Any) -> Any:
        return v - (x * v).sum(dim=-1, keepdim=True) * x

    @staticmethod
    def sphere_exp(x: Any, v: Any, eps: float = 1e-12) -> Any:
        torch = torchmod()
        tangent = ANTObject.tangent_projection(x, v)
        theta = tangent.norm(dim=-1, keepdim=True)
        unit = tangent / theta.clamp_min(eps)
        y = torch.cos(theta) * x + torch.sin(theta) * unit
        small = theta < 1e-7
        if small.any():
            y = torch.where(small, x + tangent, y)
        return y / y.norm(dim=-1, keepdim=True).clamp_min(eps)

    @staticmethod
    def sphere_log(x: Any, y: Any, eps: float = 1e-12) -> Any:
        torch = torchmod()
        dot = (x * y).sum(dim=-1, keepdim=True).clamp(-1 + 1e-7, 1 - 1e-7)
        theta = torch.acos(dot)
        tangent = y - dot * x
        return tangent * (theta / tangent.norm(dim=-1, keepdim=True).clamp_min(eps))

    @staticmethod
    def parallel_transport(x: Any, y: Any, w: Any, eps: float = 1e-12) -> Any:
        # Exact transport along the shortest non-antipodal spherical geodesic.
        denom = (1.0 + (x * y).sum(dim=-1, keepdim=True)).clamp_min(eps)
        transported = w - ((w * y).sum(dim=-1, keepdim=True) / denom) * (x + y)
        return ANTObject.tangent_projection(y, transported)

    @staticmethod
    def rank2_lie_generator(x: Any, u: Any) -> Any:
        torch = torchmod()
        x = x / x.norm().clamp_min(1e-12)
        u = ANTObject.tangent_projection(x, u)
        u = u / u.norm().clamp_min(1e-12)
        return torch.outer(u, x) - torch.outer(x, u)

    @staticmethod
    def apply_lie(generator: Any, state: Any, amplitude: float | Any) -> Any:
        torch = torchmod()
        return torch.matrix_exp(generator * amplitude) @ state

    @staticmethod
    def phasor_encode(vector: Any) -> tuple[Any, Any, int]:
        torch = torchmod()
        original_dim = int(vector.shape[-1])
        if original_dim % 2:
            vector = torch.nn.functional.pad(vector, (0, 1))
        pairs = vector.reshape(*vector.shape[:-1], -1, 2)
        radius = torch.linalg.vector_norm(pairs, dim=-1)
        phase = torch.atan2(pairs[..., 1], pairs[..., 0])
        return radius, phase, original_dim

    @staticmethod
    def phasor_decode(radius: Any, phase: Any, original_dim: int) -> Any:
        torch = torchmod()
        pairs = torch.stack([radius * torch.cos(phase), radius * torch.sin(phase)], dim=-1)
        return pairs.flatten(-2)[..., :original_dim]

    @staticmethod
    def sparse_fourier_encode(signal: Any, k: int) -> dict[str, Any]:
        torch = torchmod()
        spectrum = torch.fft.rfft(signal.float(), dim=-1)
        k = max(1, min(int(k), spectrum.shape[-1]))
        _, indices = torch.topk(spectrum.abs(), k=k, dim=-1)
        values = torch.gather(spectrum, -1, indices)
        return {"length": int(signal.shape[-1]), "indices": indices, "values": values}

    @staticmethod
    def sparse_fourier_decode(code: Mapping[str, Any]) -> Any:
        torch = torchmod()
        length = int(code["length"])
        indices, values = code["indices"], code["values"]
        shape = list(values.shape)
        shape[-1] = length // 2 + 1
        spectrum = torch.zeros(shape, dtype=values.dtype, device=values.device)
        spectrum.scatter_(-1, indices, values)
        return torch.fft.irfft(spectrum, n=length, dim=-1)

    @staticmethod
    def sentinel_mdl_score(
        distortion: float,
        bits: float,
        decode_cost: float,
        transport_cost: float,
        sentinel_penalty: float,
        beta: float = 1e-6,
        gamma: float = 1e-3,
        delta: float = 1e-3,
        eta: float = 1.0,
    ) -> float:
        return float(distortion + beta * bits + gamma * decode_cost + delta * transport_cost + eta * sentinel_penalty)

    @staticmethod
    def sentinel_accept(
        point_error: float,
        endpoint_error: float,
        length_error: float,
        task_error: float,
        thresholds: tuple[float, float, float, float] = (0.02, 0.02, 0.05, 0.02),
    ) -> bool:
        return all(v <= t for v, t in zip((point_error, endpoint_error, length_error, task_error), thresholds))


@dataclass
class ANTSharedChart:
    basis: Any
    mean: Any
    chart_id: str = "shared_pca"

    @classmethod
    def fit(cls, samples: Any, rank: int, chart_id: str = "shared_pca") -> "ANTSharedChart":
        torch = torchmod()
        X = samples.float()
        mean = X.mean(dim=0, keepdim=True)
        _, _, Vh = torch.linalg.svd(X - mean, full_matrices=False)
        rank = max(1, min(int(rank), Vh.shape[0]))
        return cls(Vh[:rank].T.contiguous(), mean.squeeze(0).contiguous(), chart_id)

    def encode(self, samples: Any, sparsity: int | None = None) -> Any:
        torch = torchmod()
        coords = (samples.float() - self.mean) @ self.basis
        if sparsity is not None and sparsity < coords.shape[-1]:
            _, idx = torch.topk(coords.abs(), k=max(1, int(sparsity)), dim=-1)
            sparse = torch.zeros_like(coords)
            sparse.scatter_(-1, idx, torch.gather(coords, -1, idx))
            coords = sparse
        return coords

    def decode(self, coordinates: Any) -> Any:
        return coordinates.float() @ self.basis.T + self.mean


@dataclass
class ANTQueenCodebook:
    generators: Any
    names: list[str] = field(default_factory=list)

    @classmethod
    def givens(cls, dimension: int, planes: Sequence[tuple[int, int]]) -> "ANTQueenCodebook":
        torch = torchmod()
        gens = []
        names = []
        for a, b in planes:
            if not (0 <= a < dimension and 0 <= b < dimension and a != b):
                raise ValueError(f"Invalid Givens plane {(a, b)} for d={dimension}")
            G = torch.zeros((dimension, dimension), dtype=torch.float32)
            G[b, a] = 1.0
            G[a, b] = -1.0
            gens.append(G)
            names.append(f"G({a},{b})")
        return cls(torch.stack(gens), names)

    def combined_generator(self, ids: Any, amplitudes: Any) -> Any:
        torch = torchmod()
        return (self.generators.index_select(0, ids.long()) * amplitudes.reshape(-1, 1, 1)).sum(dim=0)

    def decode_simultaneous(self, state: Any, ids: Any, amplitudes: Any) -> Any:
        torch = torchmod()
        A = self.combined_generator(ids, amplitudes)
        return torch.matrix_exp(A) @ state

    def decode_ordered(self, state: Any, ids: Any, amplitudes: Any) -> Any:
        torch = torchmod()
        x = state
        for idx, amp in zip(ids.long().tolist(), amplitudes):
            x = torch.matrix_exp(self.generators[idx] * amp) @ x
        return x


def ant_primitives_audit(seed: int = 7) -> dict[str, Any]:
    torch = torchmod()
    gen = torch.Generator(device="cpu").manual_seed(seed)
    d = 16
    x = torch.randn(d, generator=gen)
    x = x / x.norm()
    raw = torch.randn(d, generator=gen)
    u = ANTObject.tangent_projection(x, raw)
    u = u / u.norm()
    angle = 0.23
    v = angle * u
    y_exp = ANTObject.sphere_exp(x, v)
    A = ANTObject.rank2_lie_generator(x, u)
    y_lie = ANTObject.apply_lie(A, x, angle)
    recovered = ANTObject.sphere_log(x, y_exp)
    w = ANTObject.tangent_projection(x, torch.randn(d, generator=gen))
    w_y = ANTObject.parallel_transport(x, y_exp, w)
    radius, phase, original_dim = ANTObject.phasor_encode(x)
    x_phase = ANTObject.phasor_decode(radius, phase, original_dim)
    harmonic = torch.sin(torch.arange(128) * 2 * math.pi * 3 / 128) + 0.5 * torch.cos(torch.arange(128) * 2 * math.pi * 7 / 128)
    fft_code = ANTObject.sparse_fourier_encode(harmonic, 4)
    harmonic_hat = ANTObject.sparse_fourier_decode(fft_code)
    samples = torch.randn(64, d, generator=gen)
    chart = ANTSharedChart.fit(samples, rank=8)
    coords = chart.encode(samples)
    decoded = chart.decode(coords)
    queen = ANTQueenCodebook.givens(d, [(0, 1), (2, 3), (4, 5)])
    ids = torch.tensor([0, 2])
    amps = torch.tensor([0.1, -0.2])
    q_state = queen.decode_simultaneous(x, ids, amps)
    return {
        "sphere_exp_vs_lie_max_error": float((y_exp - y_lie).abs().max().item()),
        "sphere_log_recovery_error": float((recovered - v).norm().item()),
        "parallel_transport_tangency": float(abs(torch.dot(y_exp, w_y)).item()),
        "phasor_roundtrip_error": float((x - x_phase).norm().item()),
        "sparse_fourier_error": float((harmonic - harmonic_hat).norm().div(harmonic.norm()).item()),
        "shared_chart_error_rank8": float((samples - decoded).norm().div(samples.norm()).item()),
        "queen_state_norm_error": float(abs(q_state.norm().item() - x.norm().item())),
        "sentinel_positive": ANTObject.sentinel_accept(0.001, 0.001, 0.01, 0.001),
        "sentinel_negative": ANTObject.sentinel_accept(0.001, 0.001, 0.50, 0.001),
    }


# -----------------------------------------------------------------------------
# Built-in text corpora and benchmark prompts
# -----------------------------------------------------------------------------


BUILTIN_CALIBRATION_TEXTS = [
    "The Fourier transform changes the coordinate system but does not by itself reduce information. Compression appears only when the representation is sparse or predictable in the selected basis.",
    "A Riemannian metric assigns a local positive definite quadratic form to tangent vectors. The metric controls length and angle, while a connection controls how tangent vectors are compared at different points.",
    "In a residual neural network, each block adds a learned correction to an identity path. This creates a family of short and long computational routes through the same model.",
    "Write a Python function that checks whether brackets in a string are balanced. Explain its time and memory complexity.",
    "A shop discounts an item by 20 percent and then increases the discounted price by 25 percent. Determine whether the final price equals the original price.",
    "The JSON object must contain exactly three keys: answer, confidence, and explanation. The answer must be an integer and confidence must be a number between zero and one.",
    "A sparse codebook stores reusable atoms once and represents each observation using a short list of indices and amplitudes. The total memory depends on both dictionary cost and amortized recipe cost.",
    "Suppose a matrix has singular values 10, 4, 2, and 1. Compute the fraction of squared Frobenius energy preserved by a rank-two approximation.",
    "Translate the following sentence into German and Russian: The shortest description is not necessarily the most faithful description.",
    "A sequence begins 2, 6, 12, 20, 30. Identify the next two terms and state the generating rule.",
    "An agent follows a path on a sphere. Each step has a tangent direction and a length. Describe how the exponential map updates the point.",
    "Explain why two noncommuting rotations cannot generally be replaced by the exponential of the sum of their generators without a correction term.",
    "A language model predicts a distribution over the next token. Entropy measures uncertainty, while negative log likelihood measures surprise at the observed token.",
    "Design a small experiment that separates parameter compression, functional fidelity, and actual runtime speed. Include at least one negative control.",
    "The same endpoint can be reached by paths with different lengths and different intermediate states. Therefore endpoint agreement alone does not prove route equivalence.",
    "Given a graph with weighted edges, find the shortest path from node A to node F and explain which algorithm is appropriate when all weights are nonnegative.",
    "A model has 3 billion parameters stored in 16-bit format. Estimate the raw parameter memory and distinguish it from runtime memory including activations and caches.",
    "Implement stable softmax without overflow and explain why subtracting the maximum logit preserves the resulting probabilities.",
    "Compare Euclidean low-rank approximation with an activation-weighted approximation. Explain why the latter may have worse Frobenius error but better output fidelity.",
    "A counterfactual sentinel changes a suspected shortcut feature while preserving the intended label. It tests whether a route carries useful evidence or merely copies a spurious correlation.",
]


BUILTIN_EVAL_TEXTS = [
    "Machine learning systems should distinguish compression of stored parameters from acceleration of actual execution. A smaller representation can be slower if decoding costs dominate.",
    "The spectral theorem diagonalizes a real symmetric matrix with an orthogonal basis. Diagonalizability alone does not guarantee a compact representation because the basis itself may be dense.",
    "Natural language contains long-range dependencies, local syntax, semantic regularities, named entities, numerical patterns, code fragments, and many forms of ambiguity.",
    "Reliable scientific reporting includes positive results, negative controls, uncertainty, computational cost, and enough implementation detail for independent reproduction.",
]


BUILTIN_BENCHMARK_PROMPTS = [
    "Return only the integer result: 137 * 29.",
    "Solve for x and return only x: 4x + 7 = 55.",
    "Return valid minified JSON with keys answer and confidence. Question: What is 3/4 + 5/8?",
    "Write a concise Python function named is_prime(n) and no surrounding explanation.",
    "Sequence: 1, 4, 9, 16, 25. Give the next three terms and the rule.",
    "Explain in two sentences why an FFT is not automatically a compression algorithm.",
    "A route codec reaches the correct endpoint but changes path length by 50%. Is it faithful? Answer yes or no and give one sentence.",
    "Distinguish weight-space Frobenius error from activation-weighted functional error in two sentences.",
    "Translate into Russian: A shared codebook is useful only when its cost is amortized across many routes.",
    "Give one positive and one negative control for a phase-based neural compression experiment.",
]


# -----------------------------------------------------------------------------
# Model loading, module inspection, and tensor inventory
# -----------------------------------------------------------------------------


def get_parent_module(root: Any, dotted: str) -> tuple[Any, str]:
    if not dotted:
        raise ValueError("Cannot replace root module")
    parts = dotted.split(".")
    parent = root
    for p in parts[:-1]:
        parent = parent[int(p)] if p.isdigit() else getattr(parent, p)
    return parent, parts[-1]


def set_submodule(root: Any, dotted: str, module: Any) -> None:
    parent, leaf = get_parent_module(root, dotted)
    if leaf.isdigit():
        parent[int(leaf)] = module
    else:
        setattr(parent, leaf, module)


def resolve_module(root: Any, dotted: str) -> Any:
    if not dotted:
        return root
    cur = root
    for p in dotted.split("."):
        cur = cur[int(p)] if p.isdigit() else getattr(cur, p)
    return cur


def named_parameters_with_aliases(model: Any) -> list[tuple[str, Any]]:
    try:
        return list(model.named_parameters(remove_duplicate=False))
    except TypeError:  # older PyTorch
        return list(model.named_parameters())


def storage_key(tensor: Any) -> tuple[int, int, int, str]:
    with contextlib.suppress(Exception):
        storage = tensor.untyped_storage()
        return (int(storage.data_ptr()), int(tensor.storage_offset()), int(tensor.numel()), str(tensor.device))
    return (id(tensor), 0, int(tensor.numel()), str(tensor.device))


def tensor_role(name: str, module: Any, tensor: Any) -> str:
    torch = torchmod()
    if isinstance(module, torch.nn.Embedding):
        return "embedding"
    if isinstance(module, torch.nn.Linear):
        return "linear_weight" if name.endswith("weight") else "linear_bias"
    if isinstance(module, (torch.nn.LayerNorm,)) or "norm" in name.lower():
        return "normalization"
    if tensor.ndim == 1:
        return "vector"
    if tensor.ndim == 2:
        return "matrix"
    return "tensor"


def proposed_codec(role: str) -> str:
    if role == "linear_weight":
        return "ANT_TRAILS_PLUS_RESIDUAL"
    if role == "embedding":
        return "ROWWISE_DIRECT_QUANT"
    if role in {"normalization", "linear_bias", "vector"}:
        return "DIRECT_QUANT_OR_FP16"
    return "DIRECT_QUANT"


def inventory_model(model: Any) -> tuple[list[TensorInventoryRow], int, int]:
    modules = dict(model.named_modules())
    by_storage: dict[tuple[int, int, int, str], list[str]] = defaultdict(list)
    param_by_name = dict(named_parameters_with_aliases(model))
    for name, p in param_by_name.items():
        by_storage[storage_key(p)].append(name)

    rows: list[TensorInventoryRow] = []
    unique_bytes = 0
    logical_bytes = 0
    seen: set[tuple[int, int, int, str]] = set()
    for name, p in param_by_name.items():
        key = storage_key(p)
        aliases = by_storage[key]
        canonical = aliases[0]
        module_name = name.rsplit(".", 1)[0] if "." in name else ""
        module = modules.get(module_name, model)
        role = tensor_role(name, module, p)
        source_bytes = int(p.numel() * p.element_size())
        logical_bytes += source_bytes
        unique = key not in seen
        if unique:
            unique_bytes += source_bytes
            seen.add(key)
        rows.append(
            TensorInventoryRow(
                name=name,
                canonical_name=canonical,
                aliases=aliases,
                shape=list(p.shape),
                ndim=p.ndim,
                numel=int(p.numel()),
                dtype=str(p.dtype),
                source_bytes=source_bytes,
                trainable=bool(p.requires_grad),
                module_name=module_name,
                module_type=type(module).__name__,
                tensor_role=role,
                codec=proposed_codec(role),
                unique_storage=unique,
            )
        )
    return rows, unique_bytes, logical_bytes


def load_model_and_tokenizer(cfg: ANTConfig, device: str, dtype: Any, logger: EventLogger) -> tuple[Any, Any]:
    tr = TP["transformers"]
    kwargs: dict[str, Any] = {
        "torch_dtype": dtype,
        "low_cpu_mem_usage": cfg.low_cpu_mem_usage,
        "trust_remote_code": cfg.trust_remote_code,
    }
    if cfg.revision:
        kwargs["revision"] = cfg.revision
    if cfg.cache_dir:
        kwargs["cache_dir"] = cfg.cache_dir
    with StageTimer(logger, "model_download_and_load", model=cfg.model_id, dtype=str(dtype)):
        tokenizer = tr.AutoTokenizer.from_pretrained(
            cfg.model_id,
            revision=cfg.revision,
            cache_dir=cfg.cache_dir,
            trust_remote_code=cfg.trust_remote_code,
            use_fast=True,
        )
        model = tr.AutoModelForCausalLM.from_pretrained(cfg.model_id, **kwargs)
        model.eval()
        for p in model.parameters():
            p.requires_grad_(False)
        model.to(device)
        synchronize(device)
    return model, tokenizer


# -----------------------------------------------------------------------------
# Text loading and smart calibration sampling
# -----------------------------------------------------------------------------


def load_wikitext(split: str, limit: int, cache_dir: str | None, logger: EventLogger) -> list[str]:
    try:
        datasets = require_module("datasets", "datasets")
        with StageTimer(logger, "dataset_load", dataset="wikitext-2-raw-v1", split=split):
            ds = datasets.load_dataset("wikitext", "wikitext-2-raw-v1", split=split, cache_dir=cache_dir)
        texts = []
        for row in ds:
            text = str(row.get("text", "")).strip()
            if len(text.split()) >= 12:
                texts.append(text)
            if len(texts) >= limit:
                break
        return texts
    except Exception as exc:
        logger.emit("dataset_fallback", dataset="wikitext", error=repr(exc))
        return []


def get_candidate_texts(cfg: ANTConfig, logger: EventLogger) -> list[str]:
    texts = list(BUILTIN_CALIBRATION_TEXTS)
    if cfg.calibration_dataset == "wikitext":
        texts.extend(load_wikitext("train", cfg.calibration_candidates * 3, cfg.cache_dir, logger))
    # Deterministic deduplication.
    seen: set[str] = set()
    out = []
    for text in texts:
        key = " ".join(text.split())
        if key and key not in seen:
            out.append(key)
            seen.add(key)
        if len(out) >= cfg.calibration_candidates:
            break
    return out


def tokenize_text(tokenizer: Any, text: str, max_length: int, device: str) -> Mapping[str, Any]:
    batch = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=max_length,
        add_special_tokens=True,
    )
    return {k: v.to(device) for k, v in batch.items()}


def normalized_scores(values: Sequence[float]) -> list[float]:
    if not values:
        return []
    lo, hi = min(values), max(values)
    if hi - lo < 1e-12:
        return [0.5 for _ in values]
    return [(v - lo) / (hi - lo) for v in values]


def score_calibration_candidates(
    model: Any,
    tokenizer: Any,
    texts: Sequence[str],
    cfg: ANTConfig,
    device: str,
    logger: EventLogger,
) -> tuple[list[dict[str, Any]], list[str], dict[str, Any]]:
    torch = torchmod()
    rows: list[dict[str, Any]] = []
    hidden_vectors: list[Any] = []
    uncertain_pool: list[tuple[float, int, int, Any]] = []
    with StageTimer(logger, "smart_sampling", candidates=len(texts)):
        for idx, text in enumerate(texts):
            batch = tokenize_text(tokenizer, text, cfg.calibration_seq_len, device)
            with torch.inference_mode():
                out = model(**batch, output_hidden_states=True, use_cache=False)
            logits = out.logits[:, :-1, :].float()
            labels = batch["input_ids"][:, 1:]
            log_probs = torch.log_softmax(logits, dim=-1)
            probs = torch.softmax(logits, dim=-1)
            entropy = -(probs * log_probs).sum(dim=-1)
            nll = -log_probs.gather(-1, labels.unsqueeze(-1)).squeeze(-1)
            last_hidden = out.hidden_states[-1][:, :-1, :].float()
            pooled = last_hidden.mean(dim=1).squeeze(0)
            pooled = pooled / pooled.norm().clamp_min(1e-12)
            hidden_vectors.append(pooled.cpu())
            rows.append(
                {
                    "candidate_id": idx,
                    "tokens": int(labels.numel()),
                    "mean_entropy": float(entropy.mean().item()),
                    "mean_surprisal": float(nll.mean().item()),
                    "max_entropy": float(entropy.max().item()),
                    "text": text,
                }
            )
            topn = min(max(1, cfg.uncertain_positions // max(1, len(texts))), entropy.numel())
            vals, pos = torch.topk(entropy.flatten(), k=topn)
            full_logits = out.logits[0].float().cpu()
            for value, p in zip(vals.cpu().tolist(), pos.cpu().tolist()):
                uncertain_pool.append((float(value), idx, int(p), full_logits[int(p)].half()))
            del out, logits, labels, log_probs, probs, entropy, nll, last_hidden
            if (idx + 1) % 4 == 0:
                logger.emit("smart_sampling_progress", done=idx + 1, total=len(texts))
                clear_device_cache(device)

    ent = normalized_scores([r["mean_entropy"] for r in rows])
    sur = normalized_scores([r["mean_surprisal"] for r in rows])
    quality = [0.55 * a + 0.45 * b for a, b in zip(ent, sur)]
    H = torch.stack(hidden_vectors).float()
    H = H / H.norm(dim=1, keepdim=True).clamp_min(1e-12)
    selected: list[int] = [max(range(len(rows)), key=lambda i: quality[i])]
    while len(selected) < min(cfg.calibration_select, len(rows)):
        best_i, best_score = None, -float("inf")
        for i in range(len(rows)):
            if i in selected:
                continue
            max_sim = max(float(torch.dot(H[i], H[j]).item()) for j in selected)
            diversity = 1.0 - max_sim
            score = 0.55 * quality[i] + 0.45 * diversity
            if score > best_score:
                best_i, best_score = i, score
        assert best_i is not None
        selected.append(best_i)

    for i, r in enumerate(rows):
        r["quality_score"] = quality[i]
        r["selected"] = i in selected
        r["selection_order"] = selected.index(i) if i in selected else None

    uncertain_pool.sort(key=lambda x: x[0], reverse=True)
    uncertain_pool = uncertain_pool[: cfg.uncertain_positions]
    teacher_cache = {
        "candidate_ids": [x[1] for x in uncertain_pool],
        "positions": [x[2] for x in uncertain_pool],
        "entropy": [x[0] for x in uncertain_pool],
        "logits": torch.stack([x[3] for x in uncertain_pool]) if uncertain_pool else torch.empty((0, 0), dtype=torch.float16),
    }
    selected_texts = [texts[i] for i in selected]
    return rows, selected_texts, teacher_cache


# -----------------------------------------------------------------------------
# Activation geometry collection
# -----------------------------------------------------------------------------


class ActivationReservoir:
    def __init__(self, capacity: int, dim: int, seed: int) -> None:
        self.capacity = int(capacity)
        self.dim = int(dim)
        self.rng = random.Random(seed)
        self.rows: list[Any] = []
        self.seen = 0

    def add(self, x: Any, per_call: int) -> None:
        torch = torchmod()
        if not torch.is_tensor(x):
            return
        x = x.detach()
        if x.ndim == 1:
            flat = x.reshape(1, -1)
        else:
            flat = x.reshape(-1, x.shape[-1])
        if flat.shape[-1] != self.dim or flat.shape[0] == 0:
            return
        take = min(int(per_call), int(flat.shape[0]))
        if take <= 0:
            return
        if flat.shape[0] == take:
            idx = torch.arange(take, device=flat.device)
        else:
            idx = torch.linspace(0, flat.shape[0] - 1, steps=take, device=flat.device).long()
        sample = flat[idx].to("cpu", dtype=torch.float16)
        for row in sample:
            self.seen += 1
            if len(self.rows) < self.capacity:
                self.rows.append(row.clone())
            else:
                j = self.rng.randrange(self.seen)
                if j < self.capacity:
                    self.rows[j] = row.clone()

    def tensor(self) -> Any:
        torch = torchmod()
        if not self.rows:
            return torch.empty((0, self.dim), dtype=torch.float16)
        return torch.stack(self.rows, dim=0)


class ANTGeometryCollector:
    def __init__(self, model: Any, cfg: ANTConfig, logger: EventLogger) -> None:
        self.model = model
        self.cfg = cfg
        self.logger = logger
        self.reservoirs: dict[str, ActivationReservoir] = {}
        self.handles: list[Any] = []

    def _hook(self, name: str) -> Callable[..., None]:
        def fn(module: Any, inputs: tuple[Any, ...]) -> None:
            if not inputs:
                return
            x = inputs[0]
            self.reservoirs[name].add(x, self.cfg.geometry_vectors_per_call)

        return fn

    def __enter__(self) -> "ANTGeometryCollector":
        torch = torchmod()
        for idx, (name, module) in enumerate(self.model.named_modules()):
            if isinstance(module, torch.nn.Linear):
                self.reservoirs[name] = ActivationReservoir(
                    self.cfg.geometry_vectors_per_layer,
                    int(module.in_features),
                    self.cfg.seed + idx * 1009,
                )
                self.handles.append(module.register_forward_pre_hook(self._hook(name)))
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        for h in self.handles:
            h.remove()
        self.handles.clear()

    def tensors(self) -> dict[str, Any]:
        return {name: r.tensor() for name, r in self.reservoirs.items()}


def _effective_rank_from_rows(X: Any, center: bool = True) -> tuple[float, float, float, float, float]:
    torch = torchmod()
    if X.numel() == 0:
        return 0.0, 0.0, 0.0, 0.0, 0.0
    Xf = X.float()
    if center and Xf.shape[0] > 1:
        Xf = Xf - Xf.mean(dim=0, keepdim=True)
    s = torch.linalg.svdvals(Xf)
    eig = s.square()
    total = eig.sum().clamp_min(1e-20)
    p = eig / total
    erank = float(torch.exp(-(p * torch.log(p.clamp_min(1e-20))).sum()).item())
    stable = float((eig.sum() / eig.max().clamp_min(1e-20)).item())
    entropy = float((-(p * torch.log2(p.clamp_min(1e-20))).sum()).item())
    top1 = float(p[:1].sum().item())
    top8 = float(p[:8].sum().item())
    return erank, stable, entropy, top1, top8


def geometry_summary(name: str, x: Any, g: Any | None = None, center: bool = True) -> GeometrySummary:
    torch = torchmod()
    if x.numel() == 0:
        return GeometrySummary(
            name, 0, int(x.shape[-1]), 0.0, 0.0, 0.0, 0.0, 0.0,
            0.0, 0.0, float("inf"), 0.0, 0,
            int(g.shape[0]) if g is not None else 0, 0.0, 0.0, 0.0,
        )
    X = x.float()
    norms = X.norm(dim=1)
    X_centered = X - X.mean(dim=0, keepdim=True) if center and X.shape[0] > 1 else X
    effective_rank, stable_rank, spectral_entropy, top1, top8 = _effective_rank_from_rows(X, center)
    var = X_centered.square().mean(dim=0)
    positive = var[var > 1e-12]
    condition = float((positive.max() / positive.min()).item()) if positive.numel() else float("inf")
    Xn = X_centered / X_centered.norm(dim=1, keepdim=True).clamp_min(1e-12)
    gram = Xn @ Xn.T
    mask = ~torch.eye(gram.shape[0], dtype=torch.bool)
    mean_abs_cos = float(gram[mask].abs().mean().item()) if mask.any() else 0.0
    if g is not None and g.numel() > 0:
        G = g.float()
        gnorm = G.norm(dim=1)
        grad_erank, _, _, _, _ = _effective_rank_from_rows(G, center=False)
        mean_grad_norm = float(gnorm.mean().item())
        fisher_trace = float(G.square().mean().item())
        grad_vectors = int(G.shape[0])
    else:
        grad_vectors = 0
        mean_grad_norm = 0.0
        grad_erank = 0.0
        fisher_trace = 0.0
    return GeometrySummary(
        module_name=name,
        vectors=int(x.shape[0]),
        input_dim=int(x.shape[1]),
        mean_norm=float(norms.mean().item()),
        std_norm=float(norms.std(unbiased=False).item()),
        effective_rank=effective_rank,
        stable_rank=stable_rank,
        spectral_entropy=spectral_entropy,
        top1_variance_fraction=top1,
        top8_variance_fraction=top8,
        diagonal_condition_proxy=condition,
        mean_abs_cosine=mean_abs_cos,
        activation_bytes=int(x.numel() * x.element_size()),
        gradient_vectors=grad_vectors,
        mean_gradient_norm=mean_grad_norm,
        gradient_effective_rank=grad_erank,
        fisher_trace_proxy=fisher_trace,
    )


def collect_gradient_geometry(
    model: Any,
    tokenizer: Any,
    texts: Sequence[str],
    cfg: ANTConfig,
    device: str,
    logger: EventLogger,
) -> dict[str, Any]:
    """Collect d(loss)/d(linear output) sketches without parameter gradients."""
    torch = torchmod()
    if not cfg.gradient_geometry or not texts:
        return {}
    captured: dict[str, Any] = {}
    handles = []

    def make_hook(name: str) -> Callable[..., None]:
        def hook(module: Any, inputs: tuple[Any, ...], output: Any) -> None:
            if torch.is_tensor(output) and output.requires_grad:
                output.retain_grad()
                captured[name] = output
        return hook

    try:
        if hasattr(model, "enable_input_require_grads"):
            model.enable_input_require_grads()
        else:
            emb = model.get_input_embeddings()
            handles.append(emb.register_forward_hook(lambda m, i, o: o.requires_grad_(True)))
        for name, module in model.named_modules():
            if isinstance(module, torch.nn.Linear):
                handles.append(module.register_forward_hook(make_hook(name)))
        text_subset = list(texts)[: max(1, cfg.gradient_geometry_texts)]
        gradients: dict[str, list[Any]] = defaultdict(list)
        with StageTimer(logger, "gradient_geometry", texts=len(text_subset), seq_len=cfg.gradient_geometry_seq_len):
            for text_id, text in enumerate(text_subset):
                model.zero_grad(set_to_none=True)
                captured.clear()
                batch = tokenize_text(tokenizer, text, cfg.gradient_geometry_seq_len, device)
                out = model(**batch, labels=batch["input_ids"], use_cache=False)
                out.loss.backward()
                for name, tensor in captured.items():
                    grad = tensor.grad
                    if grad is None:
                        continue
                    flat = grad.detach().reshape(-1, grad.shape[-1])
                    take = min(cfg.gradient_vectors_per_layer, flat.shape[0])
                    if take <= 0:
                        continue
                    idx = torch.linspace(0, flat.shape[0] - 1, steps=take, device=flat.device).long()
                    gradients[name].append(flat[idx].to("cpu", dtype=torch.float16))
                del out
                model.zero_grad(set_to_none=True)
                clear_device_cache(device)
                logger.emit("gradient_geometry_progress", done=text_id + 1, total=len(text_subset), modules=len(captured))
        result = {}
        for name, chunks in gradients.items():
            G = torch.cat(chunks, dim=0)
            result[name] = G[: cfg.gradient_vectors_per_layer]
        return result
    except Exception as exc:
        logger.emit("gradient_geometry_skipped", error=repr(exc), traceback=traceback.format_exc())
        return {}
    finally:
        for h in handles:
            with contextlib.suppress(Exception):
                h.remove()
        if hasattr(model, "disable_input_require_grads"):
            with contextlib.suppress(Exception):
                model.disable_input_require_grads()
        model.zero_grad(set_to_none=True)
        clear_device_cache(device)


def collect_geometry(
    model: Any,
    tokenizer: Any,
    texts: Sequence[str],
    cfg: ANTConfig,
    device: str,
    logger: EventLogger,
) -> tuple[dict[str, Any], dict[str, Any], list[GeometrySummary]]:
    torch = torchmod()
    with StageTimer(logger, "geometry_collection", texts=len(texts)):
        with ANTGeometryCollector(model, cfg, logger) as collector:
            for idx, text in enumerate(texts):
                batch = tokenize_text(tokenizer, text, cfg.calibration_seq_len, device)
                with torch.inference_mode():
                    model(**batch, use_cache=False)
                if (idx + 1) % 2 == 0:
                    logger.emit("geometry_progress", done=idx + 1, total=len(texts))
            tensors = collector.tensors()
    gradients = collect_gradient_geometry(model, tokenizer, texts, cfg, device, logger)
    summaries = [geometry_summary(name, x, gradients.get(name), cfg.geometry_center) for name, x in tensors.items()]
    return tensors, gradients, summaries


# -----------------------------------------------------------------------------
# Quantization helpers and storage accounting
# -----------------------------------------------------------------------------


def quantize_symmetric(x: Any, bits: int, axis: int | None = None) -> tuple[Any, Any, Any]:
    torch = torchmod()
    qmax = (1 << (bits - 1)) - 1
    if axis is None:
        max_abs = x.abs().max().clamp_min(1e-12)
    else:
        max_abs = x.abs().amax(dim=axis, keepdim=True).clamp_min(1e-12)
    scale = max_abs / qmax
    q = torch.round(x / scale).clamp(-qmax, qmax).to(torch.int8)
    deq = q.float() * scale.float()
    return q, scale, deq


def packed_quant_bytes(numel: int, bits: int, scales: int = 1, scale_bytes: int = 2) -> int:
    return int(math.ceil(numel * bits / 8.0) + scales * scale_bytes)


def direct_quant_audit(name: str, tensor: Any, bits: int, role: str, chunk_rows: int = 1024) -> dict[str, Any]:
    """Chunked fake-quant audit that never materializes a huge FP32 embedding twice."""
    torch = torchmod()
    src = tensor.detach().cpu()
    if src.numel() == 0:
        return {"name": name, "bits": bits, "role": role, "bytes": 0, "relative_rmse": 0.0, "cosine": 1.0}
    qmax = (1 << (bits - 1)) - 1
    sq_err = 0.0
    sq_ref = 0.0
    sq_deq = 0.0
    dot = 0.0
    if src.ndim == 2 and src.shape[0] > 1:
        scales = int(src.shape[0])
        for start in range(0, src.shape[0], chunk_rows):
            x = src[start : start + chunk_rows].float()
            max_abs = x.abs().amax(dim=1, keepdim=True).clamp_min(1e-12)
            scale = max_abs / qmax
            q = torch.round(x / scale).clamp(-qmax, qmax)
            deq = q * scale
            sq_err += float((x - deq).square().sum().item())
            sq_ref += float(x.square().sum().item())
            sq_deq += float(deq.square().sum().item())
            dot += float((x * deq).sum().item())
            del x, max_abs, scale, q, deq
    else:
        scales = 1
        flat = src.reshape(-1)
        max_abs = float(flat.abs().max().item())
        scale_value = max(max_abs / qmax, 1e-12)
        chunk = max(1, chunk_rows * 4096)
        for start in range(0, flat.numel(), chunk):
            x = flat[start : start + chunk].float()
            q = torch.round(x / scale_value).clamp(-qmax, qmax)
            deq = q * scale_value
            sq_err += float((x - deq).square().sum().item())
            sq_ref += float(x.square().sum().item())
            sq_deq += float(deq.square().sum().item())
            dot += float((x * deq).sum().item())
            del x, q, deq
    relative_rmse = math.sqrt(sq_err / max(sq_ref, 1e-30))
    cosine = dot / max(math.sqrt(sq_ref * sq_deq), 1e-30)
    return {
        "name": name,
        "bits": bits,
        "role": role,
        "numel": int(src.numel()),
        "bytes": packed_quant_bytes(int(src.numel()), bits, scales),
        "source_fp16_bytes": int(src.numel() * 2),
        "relative_rmse": float(relative_rmse),
        "cosine": float(cosine),
    }



def fake_quantize_model_inplace(model: Any, bits: int, logger: EventLogger, chunk_rows: int = 512) -> None:
    """Quantize-dequantize every unique parameter in place on CPU.

    This is an end-to-end fidelity baseline. It does not claim packed INT4/INT8
    runtime speed because the resulting tensors remain floating-point.
    """
    torch = torchmod()
    qmax = (1 << (bits - 1)) - 1
    seen: set[tuple[int, int, int, str]] = set()
    modules = dict(model.named_modules())
    with StageTimer(logger, "fake_quantize_model", bits=bits):
        for idx, (name, p) in enumerate(named_parameters_with_aliases(model)):
            key = storage_key(p)
            if key in seen:
                continue
            seen.add(key)
            data = p.data
            if data.device.type != "cpu":
                raise RuntimeError("fake_quantize_model_inplace expects a CPU model")
            if data.ndim == 2 and data.shape[0] > 1:
                for start_row in range(0, data.shape[0], chunk_rows):
                    stop = min(start_row + chunk_rows, data.shape[0])
                    x = data[start_row:stop].float()
                    scale = x.abs().amax(dim=1, keepdim=True).clamp_min(1e-12) / qmax
                    q = torch.round(x / scale).clamp(-qmax, qmax)
                    data[start_row:stop].copy_((q * scale).to(data.dtype))
                    del x, scale, q
            else:
                flat = data.reshape(-1)
                max_abs = flat.abs().max().float().clamp_min(1e-12)
                scale = max_abs / qmax
                block_size = max(1, chunk_rows * 4096)
                for start_elem in range(0, flat.numel(), block_size):
                    stop = min(start_elem + block_size, flat.numel())
                    x = flat[start_elem:stop].float()
                    q = torch.round(x / scale).clamp(-qmax, qmax)
                    flat[start_elem:stop].copy_((q * scale).to(flat.dtype))
                    del x, q
            if (idx + 1) % 32 == 0:
                logger.emit("fake_quant_progress", bits=bits, parameters_done=idx + 1)
                gc.collect()


# -----------------------------------------------------------------------------
# Randomized SVD and ANT trail factorization
# -----------------------------------------------------------------------------


def matmul_chunked_left(W: Any, X: Any, chunk_rows: int) -> Any:
    torch = torchmod()
    if W.shape[0] <= chunk_rows:
        return W @ X
    parts = []
    for start in range(0, W.shape[0], chunk_rows):
        parts.append(W[start : start + chunk_rows] @ X)
    return torch.cat(parts, dim=0)


def matmul_chunked_transpose_left(W: Any, X: Any, chunk_rows: int) -> Any:
    # Computes W.T @ X without materializing extra copies.
    torch = torchmod()
    out = torch.zeros((W.shape[1], X.shape[1]), dtype=torch.float32)
    for start in range(0, W.shape[0], chunk_rows):
        stop = min(start + chunk_rows, W.shape[0])
        out += W[start:stop].T @ X[start:stop]
    return out


def randomized_svd(
    W_in: Any,
    rank: int,
    oversample: int,
    n_iter: int,
    seed: int,
    exact_max_elements: int,
    chunk_rows: int,
) -> tuple[Any, Any, Any, str]:
    torch = torchmod()
    W = W_in.detach().cpu().float().contiguous()
    m, n = map(int, W.shape)
    rank = max(1, min(rank, m, n))
    if m * n <= exact_max_elements or rank >= min(m, n) - 2:
        U, S, Vh = torch.linalg.svd(W, full_matrices=False)
        return U[:, :rank], S[:rank], Vh[:rank, :], "exact_svd"
    q = min(min(m, n), rank + max(2, oversample))
    gen = torch.Generator(device="cpu")
    gen.manual_seed(seed)
    omega = torch.randn((n, q), generator=gen, dtype=torch.float32)
    Y = matmul_chunked_left(W, omega, chunk_rows)
    Q, _ = torch.linalg.qr(Y, mode="reduced")
    for _ in range(max(0, n_iter)):
        Z = matmul_chunked_transpose_left(W, Q, chunk_rows)
        Z, _ = torch.linalg.qr(Z, mode="reduced")
        Y = matmul_chunked_left(W, Z, chunk_rows)
        Q, _ = torch.linalg.qr(Y, mode="reduced")
    B = matmul_chunked_transpose_left(W, Q, chunk_rows).T  # Q.T @ W
    Ub, S, Vh = torch.linalg.svd(B, full_matrices=False)
    U = Q @ Ub[:, :rank]
    return U.contiguous(), S[:rank].contiguous(), Vh[:rank, :].contiguous(), "randomized_svd"


def compute_geometry_order(
    S: Any, Vh: Any, X: Any | None, U: Any | None = None, G: Any | None = None
) -> tuple[Any, Any]:
    """First-order trail utility: sigma^2 E[(x·v)^2] E[(g·u)^2]."""
    torch = torchmod()
    if X is None or X.numel() == 0 or X.shape[1] != Vh.shape[1]:
        input_usage = torch.ones_like(S)
    else:
        input_usage = (X.float() @ Vh.T).square().mean(dim=0)
    if G is None or U is None or G.numel() == 0 or G.shape[1] != U.shape[0]:
        output_sensitivity = torch.ones_like(S)
    else:
        output_sensitivity = (G.float() @ U).square().mean(dim=0)
    utility = S.square() * input_usage * output_sensitivity
    order = torch.argsort(utility, descending=True)
    return order, utility


def factor_probe_error(W: Any, U: Any, S: Any, Vh: Any, indices: Any, seed: int, probes: int = 16) -> float:
    torch = torchmod()
    m, n = W.shape
    gen = torch.Generator(device="cpu")
    gen.manual_seed(seed)
    Z = torch.randn((n, probes), generator=gen)
    target = W.float() @ Z
    idx = indices.long()
    approx = U[:, idx].float() @ (S[idx].float().unsqueeze(1) * (Vh[idx, :].float() @ Z))
    return float((target - approx).norm().div(target.norm().clamp_min(1e-12)).item())


def factor_activation_error(W: Any, U: Any, S: Any, Vh: Any, indices: Any, X: Any | None) -> float | None:
    if X is None or X.numel() == 0 or X.shape[1] != W.shape[1]:
        return None
    idx = indices.long()
    Xf = X.float()
    target = Xf @ W.float().T
    hidden = Xf @ Vh[idx, :].float().T
    approx = (hidden * S[idx].float()) @ U[:, idx].float().T
    return float((target - approx).norm().div(target.norm().clamp_min(1e-12)).item())


def trail_payload_bytes(out_dim: int, in_dim: int, rank: int, bits: int, bias_numel: int = 0) -> int:
    # U and V directions plus one fp16 amplitude per trail and fp16 bias.
    vectors = rank * (out_dim + in_dim)
    scales = rank * 2  # one scale for U trail and one for V trail
    return packed_quant_bytes(vectors, bits, scales=scales) + rank * 2 + bias_numel * 2


def sparse_residual_payload_bytes(numel: int, density: float, bits: int = 8) -> int:
    nnz = int(math.ceil(numel * density))
    # 32-bit flattened index + quantized value + fp16 global scale.
    return nnz * (4 + max(1, bits // 8)) + 2


# -----------------------------------------------------------------------------
# ANT runtime modules
# -----------------------------------------------------------------------------


class ANTLinearBase:
    """Marker interface used without importing torch.nn at module import time."""



def make_ant_linear_class() -> type:
    torch = torchmod()

    class ANTLinear(torch.nn.Module, ANTLinearBase):
        def __init__(
            self,
            in_features: int,
            out_features: int,
            U: Any,
            S: Any,
            Vh: Any,
            geometry_order: Any,
            bias: Any | None,
            source_name: str,
            quant_bits: int,
            residual_policy: str = "none",
            residual_indices: Any | None = None,
            residual_values: Any | None = None,
            residual_scale: Any | None = None,
        ) -> None:
            super().__init__()
            self.in_features = int(in_features)
            self.out_features = int(out_features)
            self.source_name = source_name
            self.quant_bits = int(quant_bits)
            # Factors are stored as fp16/bf16 runtime tensors. Deployment payload is
            # accounted at quant_bits; fake-quantization can be enabled below.
            self.register_buffer("U", U.contiguous())
            self.register_buffer("S", S.contiguous())
            self.register_buffer("Vh", Vh.contiguous())
            self.register_buffer("geometry_order", geometry_order.long().contiguous())
            if bias is None:
                self.register_buffer("bias", None)
            else:
                self.register_buffer("bias", bias.contiguous())
            self.method = "svd"
            self.active_rank = int(S.numel())
            self.residual_policy = residual_policy
            if residual_indices is not None:
                self.register_buffer("residual_indices", residual_indices.long())
                self.register_buffer("residual_values", residual_values)
                self.register_buffer("residual_scale", residual_scale)
            else:
                self.register_buffer("residual_indices", None)
                self.register_buffer("residual_values", None)
                self.register_buffer("residual_scale", None)

        def set_variant(self, method: str, rank: int) -> None:
            if method not in {"svd", "geometry"}:
                raise ValueError(f"Unknown ANT method: {method}")
            self.method = method
            self.active_rank = max(1, min(int(rank), int(self.S.numel())))

        def active_indices(self) -> Any:
            if self.method == "geometry":
                return self.geometry_order[: self.active_rank]
            return torch.arange(self.active_rank, device=self.S.device)

        def forward(self, x: Any) -> Any:
            idx = self.active_indices()
            V = self.Vh.index_select(0, idx)
            U = self.U.index_select(1, idx)
            S = self.S.index_select(0, idx)
            h = torch.nn.functional.linear(x, V)
            h = h * S
            y = torch.nn.functional.linear(h, U, self.bias)
            if self.residual_policy == "sparse_int8" and self.residual_indices is not None:
                # COO residual path. Kept deliberately explicit; it is a correctness
                # implementation, not claimed to be an optimized kernel.
                flat_x = x.reshape(-1, x.shape[-1])
                rows = self.residual_indices[:, 0]
                cols = self.residual_indices[:, 1]
                vals = self.residual_values.float() * self.residual_scale.float()
                contrib = flat_x[:, cols].float() * vals.unsqueeze(0)
                extra = torch.zeros((flat_x.shape[0], self.out_features), device=x.device, dtype=torch.float32)
                extra.index_add_(1, rows, contrib)
                y = y + extra.to(y.dtype).reshape(*x.shape[:-1], self.out_features)
            return y

        def estimated_payload(self, bits: int | None = None) -> int:
            bits = int(bits or self.quant_bits)
            base = trail_payload_bytes(
                self.out_features,
                self.in_features,
                self.active_rank,
                bits,
                self.out_features if self.bias is not None else 0,
            )
            if self.residual_indices is not None:
                base += int(self.residual_indices.numel() * self.residual_indices.element_size())
                base += int(self.residual_values.numel() * self.residual_values.element_size())
                base += int(self.residual_scale.numel() * self.residual_scale.element_size())
            return base

    return ANTLinear


# -----------------------------------------------------------------------------
# Layer digestion and factor cache
# -----------------------------------------------------------------------------


def rank_for_ratio(module: Any, ratio: float, rank_cap: int) -> int:
    return max(1, min(int(math.ceil(min(module.in_features, module.out_features) * ratio)), rank_cap))


def max_candidate_rank(module: Any, cfg: ANTConfig) -> int:
    max_ratio = max(cfg.rank_ratios)
    base = rank_for_ratio(module, max_ratio, cfg.rank_cap)
    candidate = int(math.ceil(base * cfg.candidate_rank_multiplier))
    return max(1, min(candidate, cfg.rank_cap, module.in_features, module.out_features))


def factor_cache_path(root: Path, module_name: str) -> Path:
    return root / "digest" / "factors" / f"{slugify(module_name)}.pt"


def digest_linear_layer(
    module_name: str,
    module: Any,
    X: Any | None,
    G: Any | None,
    geom: GeometrySummary | None,
    cfg: ANTConfig,
    logger: EventLogger,
    module_index: int,
) -> LayerDigestSummary:
    torch = torchmod()
    path = factor_cache_path(cfg.root, module_name)
    if cfg.resume and path.exists():
        payload = torch.load(path, map_location="cpu", weights_only=False)
        return LayerDigestSummary(**payload["summary"])

    W = module.weight.detach().cpu()
    candidate_rank = max_candidate_rank(module, cfg)
    t0 = time.perf_counter()
    try:
        U, S, Vh, decomposition = randomized_svd(
            W,
            candidate_rank,
            cfg.svd_oversample,
            cfg.svd_power_iterations,
            cfg.seed + module_index * 1543,
            cfg.exact_svd_max_elements,
            cfg.decomposition_chunk_rows,
        )
        order, utility = compute_geometry_order(S, Vh, X, U, G)
        elapsed = time.perf_counter() - t0
        wnorm = float(W.float().norm().item())
        candidate_energy = float(S.square().sum().div(W.float().square().sum().clamp_min(1e-20)).item())
        summary = LayerDigestSummary(
            module_name=module_name,
            in_features=int(module.in_features),
            out_features=int(module.out_features),
            weight_numel=int(W.numel()),
            weight_bytes=int(W.numel() * W.element_size()),
            decomposition=decomposition,
            candidate_rank=int(candidate_rank),
            rank_cap_hit=bool(candidate_rank >= cfg.rank_cap and cfg.rank_cap < min(W.shape)),
            decomposition_seconds=elapsed,
            weight_frobenius=wnorm,
            candidate_energy_fraction=candidate_energy,
            geometry_vectors=int(X.shape[0]) if X is not None else 0,
            geometry_effective_rank=geom.effective_rank if geom is not None else None,
            factor_file=str(path.relative_to(cfg.root)),
        )
        payload = {
            "U": U.to(torch.float16),
            "S": S.to(torch.float16),
            "Vh": Vh.to(torch.float16),
            "geometry_order": order,
            "geometry_utility": utility.to(torch.float32),
            "bias": module.bias.detach().cpu().to(torch.float16) if module.bias is not None else None,
            "summary": dataclasses.asdict(summary),
        }
        path.parent.mkdir(parents=True, exist_ok=True)
        torch.save(payload, path)
        logger.emit(
            "layer_digested",
            module=module_name,
            shape=f"{module.out_features}x{module.in_features}",
            candidate_rank=candidate_rank,
            decomposition=decomposition,
            seconds=elapsed,
            energy=candidate_energy,
        )
        return summary
    except Exception as exc:
        elapsed = time.perf_counter() - t0
        summary = LayerDigestSummary(
            module_name=module_name,
            in_features=int(module.in_features),
            out_features=int(module.out_features),
            weight_numel=int(W.numel()),
            weight_bytes=int(W.numel() * W.element_size()),
            decomposition="failed",
            candidate_rank=int(candidate_rank),
            rank_cap_hit=False,
            decomposition_seconds=elapsed,
            weight_frobenius=float(W.float().norm().item()),
            candidate_energy_fraction=0.0,
            geometry_vectors=int(X.shape[0]) if X is not None else 0,
            geometry_effective_rank=geom.effective_rank if geom is not None else None,
            factor_file=str(path.relative_to(cfg.root)),
            failure=repr(exc),
        )
        path.parent.mkdir(parents=True, exist_ok=True)
        torch.save({"summary": dataclasses.asdict(summary)}, path)
        logger.emit("layer_digest_failed", module=module_name, error=repr(exc), seconds=elapsed)
        return summary


def digest_all_linear_layers(
    model: Any,
    activations: Mapping[str, Any],
    gradients: Mapping[str, Any],
    geometry_rows: Sequence[GeometrySummary],
    cfg: ANTConfig,
    logger: EventLogger,
) -> list[LayerDigestSummary]:
    torch = torchmod()
    geom_map = {g.module_name: g for g in geometry_rows}
    linear_modules = [(name, module) for name, module in model.named_modules() if isinstance(module, torch.nn.Linear)]
    rows: list[LayerDigestSummary] = []
    with StageTimer(logger, "all_linear_digestion", layers=len(linear_modules)):
        for idx, (name, module) in enumerate(linear_modules):
            rows.append(digest_linear_layer(name, module, activations.get(name), gradients.get(name), geom_map.get(name), cfg, logger, idx))
    return rows


def layer_rate_distortion_rows(
    model: Any,
    activations: Mapping[str, Any],
    gradients: Mapping[str, Any],
    cfg: ANTConfig,
    logger: EventLogger,
) -> list[dict[str, Any]]:
    torch = torchmod()
    rows: list[dict[str, Any]] = []
    modules = dict(model.named_modules())
    for idx, (name, module) in enumerate(modules.items()):
        if not isinstance(module, torch.nn.Linear):
            continue
        path = factor_cache_path(cfg.root, name)
        if not path.exists():
            continue
        payload = torch.load(path, map_location="cpu", weights_only=False)
        if "U" not in payload:
            continue
        U, S, Vh = payload["U"].float(), payload["S"].float(), payload["Vh"].float()
        order = payload["geometry_order"].long()
        utility = payload.get("geometry_utility", S.square()).float()
        W = module.weight.detach().cpu()
        X = activations.get(name)
        for ratio in cfg.rank_ratios:
            r = min(rank_for_ratio(module, ratio, cfg.rank_cap), int(S.numel()))
            for method in ("svd", "geometry"):
                indices = torch.arange(r) if method == "svd" else order[:r]
                probe = factor_probe_error(W, U, S, Vh, indices, cfg.seed + idx * 17 + r)
                act = factor_activation_error(W, U, S, Vh, indices, X)
                utility_fraction = float(utility[indices].sum().div(utility.sum().clamp_min(1e-20)).item())
                payload_bytes = trail_payload_bytes(
                    module.out_features,
                    module.in_features,
                    r,
                    cfg.trail_quant_bits,
                    module.out_features if module.bias is not None else 0,
                )
                if cfg.residual_policy == "sparse_int8":
                    payload_bytes += sparse_residual_payload_bytes(int(W.numel()), cfg.residual_density)
                rows.append(
                    {
                        "module_name": name,
                        "method": method,
                        "rank_ratio": ratio,
                        "rank": r,
                        "candidate_rank": int(S.numel()),
                        "in_features": int(module.in_features),
                        "out_features": int(module.out_features),
                        "source_bytes": int(W.numel() * W.element_size()),
                        "payload_bytes": payload_bytes,
                        "compression": float((W.numel() * W.element_size()) / max(1, payload_bytes)),
                        "random_probe_relative_error": probe,
                        "activation_relative_error": act,
                        "geometry_utility_fraction": utility_fraction,
                    }
                )
    return rows


def build_sparse_residual(W: Any, U: Any, S: Any, Vh: Any, indices: Any, density: float) -> tuple[Any, Any, Any]:
    torch = torchmod()
    idx = indices.long()
    approx = U[:, idx].float() @ (S[idx].float().unsqueeze(1) * Vh[idx, :].float())
    residual = W.float() - approx
    nnz = max(1, min(residual.numel(), int(math.ceil(residual.numel() * density))))
    vals, flat_idx = torch.topk(residual.abs().flatten(), nnz)
    signed = residual.flatten()[flat_idx]
    rows = flat_idx // residual.shape[1]
    cols = flat_idx % residual.shape[1]
    max_abs = signed.abs().max().clamp_min(1e-12)
    scale = (max_abs / 127.0).reshape(1)
    q = torch.round(signed / scale).clamp(-127, 127).to(torch.int8)
    rc = torch.stack([rows, cols], dim=1).to(torch.int32)
    return rc, q, scale.to(torch.float16)


def replace_linears_with_ant(model: Any, cfg: ANTConfig, logger: EventLogger) -> dict[str, Any]:
    torch = torchmod()
    ANTLinear = make_ant_linear_class()
    replacements: dict[str, Any] = {}
    linear_modules = [(name, module) for name, module in model.named_modules() if isinstance(module, torch.nn.Linear)]
    with StageTimer(logger, "build_ant_runtime", layers=len(linear_modules)):
        for name, module in linear_modules:
            path = factor_cache_path(cfg.root, name)
            if not path.exists():
                logger.emit("ant_runtime_skip", module=name, reason="missing_factor_file")
                continue
            payload = torch.load(path, map_location="cpu", weights_only=False)
            if "U" not in payload:
                logger.emit("ant_runtime_skip", module=name, reason="factorization_failed")
                continue
            U = payload["U"]
            S = payload["S"]
            Vh = payload["Vh"]
            order = payload["geometry_order"]
            # The executable model uses fake-quantized/dequantized factors so its
            # fidelity corresponds to the bit budget used in payload accounting.
            if cfg.trail_quant_bits < 16:
                _, _, U_deq = quantize_symmetric(U.float(), cfg.trail_quant_bits, axis=0)
                _, _, V_deq = quantize_symmetric(Vh.float(), cfg.trail_quant_bits, axis=1)
                U = U_deq.to(torch.float16)
                Vh = V_deq.to(torch.float16)
            residual_indices = residual_values = residual_scale = None
            if cfg.residual_policy == "sparse_int8" and cfg.residual_density > 0:
                default_rank = min(rank_for_ratio(module, max(cfg.rank_ratios), cfg.rank_cap), int(S.numel()))
                indices = order[:default_rank]
                residual_indices, residual_values, residual_scale = build_sparse_residual(
                    module.weight.detach().cpu(), U.float(), S.float(), Vh.float(), indices, cfg.residual_density
                )
            ant = ANTLinear(
                module.in_features,
                module.out_features,
                U,
                S,
                Vh,
                order,
                payload.get("bias"),
                source_name=name,
                quant_bits=cfg.trail_quant_bits,
                residual_policy=cfg.residual_policy,
                residual_indices=residual_indices,
                residual_values=residual_values,
                residual_scale=residual_scale,
            )
            set_submodule(model, name, ant)
            replacements[name] = ant
    return replacements


def set_ant_variant(model: Any, method: str, ratio: float, cfg: ANTConfig) -> tuple[int, int, float, float]:
    dense_macs = 0.0
    ant_macs = 0.0
    payload = 0
    layers = 0
    for module in model.modules():
        if isinstance(module, ANTLinearBase):
            r = max(1, min(int(math.ceil(min(module.in_features, module.out_features) * ratio)), cfg.rank_cap, int(module.S.numel())))
            module.set_variant(method, r)
            dense_macs += float(module.in_features * module.out_features)
            ant_macs += float(r * (module.in_features + module.out_features))
            payload += int(module.estimated_payload(cfg.trail_quant_bits))
            layers += 1
    return layers, payload, dense_macs, ant_macs


# -----------------------------------------------------------------------------
# Teacher cache and behavioural evaluation
# -----------------------------------------------------------------------------


def make_chat_or_plain(tokenizer: Any, prompt: str, device: str) -> Mapping[str, Any]:
    if hasattr(tokenizer, "apply_chat_template") and getattr(tokenizer, "chat_template", None):
        messages = [{"role": "user", "content": prompt}]
        batch = tokenizer.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt",
        )
        return {k: v.to(device) for k, v in batch.items()}
    return tokenize_text(tokenizer, prompt, 512, device)


def prepare_eval_token_stream(tokenizer: Any, cfg: ANTConfig, logger: EventLogger) -> Any:
    torch = torchmod()
    texts = load_wikitext("test", 512, cfg.cache_dir, logger)
    if not texts:
        texts = BUILTIN_EVAL_TEXTS * 64
    joined = "\n\n".join(texts)
    ids = tokenizer(joined, return_tensors="pt", add_special_tokens=True)["input_ids"][0]
    if ids.numel() < cfg.eval_tokens + 1:
        reps = int(math.ceil((cfg.eval_tokens + 1) / max(1, ids.numel())))
        ids = ids.repeat(reps)
    return ids[: cfg.eval_tokens + 1].contiguous()


def evaluate_perplexity(model: Any, token_ids: Any, cfg: ANTConfig, device: str, logger: EventLogger, variant: str) -> tuple[float, float]:
    torch = torchmod()
    losses: list[float] = []
    total_tokens = 0
    with StageTimer(logger, "perplexity", variant=variant, tokens=int(token_ids.numel())):
        for start in range(0, token_ids.numel() - 1, cfg.eval_stride):
            end = min(start + cfg.eval_seq_len + 1, token_ids.numel())
            if end - start < 3:
                break
            chunk = token_ids[start:end].unsqueeze(0).to(device)
            with torch.inference_mode():
                # Causal-LM classes shift labels internally; passing pre-shifted
                # labels would accidentally evaluate a two-token prediction task.
                out = model(input_ids=chunk, labels=chunk, use_cache=False)
            n = int(chunk.shape[1] - 1)
            losses.append(float(out.loss.item()) * n)
            total_tokens += n
            if end >= token_ids.numel():
                break
    nll = sum(losses) / max(1, total_tokens)
    ppl = float(math.exp(min(50.0, nll)))
    return nll, ppl


def collect_teacher_fidelity_cache(
    model: Any,
    tokenizer: Any,
    texts: Sequence[str],
    cfg: ANTConfig,
    device: str,
    logger: EventLogger,
) -> dict[str, Any]:
    torch = torchmod()
    records = []
    budget_per_text = max(1, cfg.uncertain_positions // max(1, len(texts)))
    with StageTimer(logger, "teacher_fidelity_cache", texts=len(texts)):
        for text_id, text in enumerate(texts):
            batch = tokenize_text(tokenizer, text, cfg.calibration_seq_len, device)
            with torch.inference_mode():
                logits = model(**batch, use_cache=False).logits[0].float()
            probs = torch.softmax(logits[:-1], dim=-1)
            logp = torch.log_softmax(logits[:-1], dim=-1)
            entropy = -(probs * logp).sum(dim=-1)
            take = min(budget_per_text, entropy.numel())
            vals, pos = torch.topk(entropy, take)
            for e, p in zip(vals.cpu(), pos.cpu()):
                full = logits[int(p)].half().cpu()
                topv, topi = torch.topk(full.float(), min(cfg.fidelity_topk, full.numel()))
                records.append(
                    {
                        "text_id": text_id,
                        "position": int(p),
                        "entropy": float(e),
                        "top_indices": topi.to(torch.int32),
                        "top_logits": topv.to(torch.float16),
                        "logsumexp": torch.logsumexp(full.float(), dim=-1).to(torch.float32),
                        "argmax": int(torch.argmax(full).item()),
                        "full_logits": full,
                    }
                )
    return {"texts": list(texts), "records": records}


def evaluate_fidelity(
    model: Any,
    tokenizer: Any,
    cache: Mapping[str, Any],
    cfg: ANTConfig,
    device: str,
    logger: EventLogger,
    variant: str,
) -> dict[str, float]:
    torch = torchmod()
    by_text: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for rec in cache["records"]:
        by_text[int(rec["text_id"])].append(rec)
    kls: list[float] = []
    agreements: list[float] = []
    mses: list[float] = []
    cosines: list[float] = []
    with StageTimer(logger, "fidelity", variant=variant, positions=len(cache["records"])):
        for text_id, recs in by_text.items():
            batch = tokenize_text(tokenizer, cache["texts"][text_id], cfg.calibration_seq_len, device)
            with torch.inference_mode():
                logits = model(**batch, use_cache=False).logits[0].float().cpu()
            for rec in recs:
                p = int(rec["position"])
                student = logits[p]
                teacher = rec["full_logits"].float()
                tp = torch.softmax(teacher, dim=-1)
                tlp = torch.log_softmax(teacher, dim=-1)
                slp = torch.log_softmax(student, dim=-1)
                kls.append(float((tp * (tlp - slp)).sum().item()))
                agreements.append(float(int(torch.argmax(student).item() == int(rec["argmax"]))))
                mses.append(float(torch.mean((teacher - student).square()).item()))
                cosines.append(float(torch.nn.functional.cosine_similarity(teacher, student, dim=0).item()))
    return {
        "fidelity_kl": float(statistics.mean(kls)) if kls else float("nan"),
        "fidelity_top1_agreement": float(statistics.mean(agreements)) if agreements else float("nan"),
        "fidelity_logit_mse": float(statistics.mean(mses)) if mses else float("nan"),
        "fidelity_cosine": float(statistics.mean(cosines)) if cosines else float("nan"),
    }


def generation_benchmark(
    model: Any,
    tokenizer: Any,
    prompts: Sequence[str],
    cfg: ANTConfig,
    device: str,
    logger: EventLogger,
    variant: str,
) -> tuple[dict[str, float], list[dict[str, Any]]]:
    torch = torchmod()
    rows = []
    total_tokens = 0
    total_seconds = 0.0
    first_tokens: list[float] = []
    chosen = list(prompts)[: cfg.benchmark_prompts]
    with StageTimer(logger, "generation_benchmark", variant=variant, prompts=len(chosen)):
        for prompt_id, prompt in enumerate(chosen):
            batch = make_chat_or_plain(tokenizer, prompt, device)
            # First-token latency with KV cache setup.
            synchronize(device)
            t0 = time.perf_counter()
            with torch.inference_mode():
                first = model(**batch, use_cache=True)
            synchronize(device)
            first_seconds = time.perf_counter() - t0
            first_tokens.append(first_seconds)
            del first
            clear_device_cache(device)

            synchronize(device)
            t0 = time.perf_counter()
            with torch.inference_mode():
                output = model.generate(
                    **batch,
                    max_new_tokens=cfg.generation_max_new_tokens,
                    do_sample=False,
                    use_cache=True,
                    pad_token_id=tokenizer.eos_token_id,
                )
            synchronize(device)
            elapsed = time.perf_counter() - t0
            prompt_len = int(batch["input_ids"].shape[-1])
            generated = output[0, prompt_len:]
            text = tokenizer.decode(generated, skip_special_tokens=True)
            n = int(generated.numel())
            total_tokens += n
            total_seconds += elapsed
            rows.append(
                {
                    "variant": variant,
                    "prompt_id": prompt_id,
                    "prompt": prompt,
                    "response": text,
                    "generated_tokens": n,
                    "seconds": elapsed,
                    "tokens_per_second": n / max(elapsed, 1e-12),
                    "first_token_seconds": first_seconds,
                }
            )
            del output, generated
            clear_device_cache(device)
    return (
        {
            "generation_tokens_per_second": total_tokens / max(total_seconds, 1e-12),
            "generation_seconds": total_seconds,
            "first_token_seconds": float(statistics.median(first_tokens)) if first_tokens else float("nan"),
        },
        rows,
    )


# -----------------------------------------------------------------------------
# Variant storage/MAC accounting
# -----------------------------------------------------------------------------


def source_parameter_bytes(model: Any) -> int:
    seen: set[tuple[int, int, int, str]] = set()
    total = 0
    for _, p in named_parameters_with_aliases(model):
        key = storage_key(p)
        if key in seen:
            continue
        seen.add(key)
        total += int(p.numel() * p.element_size())
    return total


def non_linear_payload_from_inventory(rows: Sequence[TensorInventoryRow], bits: int = 8) -> int:
    total = 0
    seen: set[str] = set()
    for r in rows:
        if not r.unique_storage or r.canonical_name in seen:
            continue
        seen.add(r.canonical_name)
        if r.tensor_role == "linear_weight":
            continue
        scales = r.shape[0] if r.tensor_role == "embedding" and len(r.shape) == 2 else 1
        total += packed_quant_bytes(r.numel, bits, scales=scales)
    return total


def aggregate_layer_errors(rows: Sequence[Mapping[str, Any]], method: str, ratio: float) -> tuple[float | None, float | None]:
    selected = [r for r in rows if r["method"] == method and abs(float(r["rank_ratio"]) - ratio) < 1e-12]
    if not selected:
        return None, None
    weights = [float(r["source_bytes"]) for r in selected]
    probe = sum(float(r["random_probe_relative_error"]) * w for r, w in zip(selected, weights)) / sum(weights)
    acts = [(r["activation_relative_error"], w) for r, w in zip(selected, weights) if r["activation_relative_error"] is not None]
    act = sum(float(v) * w for v, w in acts) / sum(w for _, w in acts) if acts else None
    return probe, act


# -----------------------------------------------------------------------------
# Reporting
# -----------------------------------------------------------------------------


def dataframe_write(rows: Sequence[Any], path: Path) -> None:
    pd = pdmod()
    normalized = [dataclasses.asdict(r) if dataclasses.is_dataclass(r) else dict(r) for r in rows]
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(normalized).to_csv(path, index=False)


def markdown_table(df: Any, max_rows: int | None = None) -> str:
    if max_rows is not None:
        df = df.head(max_rows)
    try:
        return df.to_markdown(index=False)
    except Exception:
        buf = io.StringIO()
        df.to_csv(buf, index=False)
        return "```csv\n" + buf.getvalue() + "```"


def generate_report(
    cfg: ANTConfig,
    inventory_rows: Sequence[TensorInventoryRow],
    geometry_rows: Sequence[GeometrySummary],
    digest_rows: Sequence[LayerDigestSummary],
    rd_rows: Sequence[Mapping[str, Any]],
    variants: Sequence[VariantResult],
    direct_quant_rows: Sequence[Mapping[str, Any]],
    environment: Mapping[str, Any],
) -> None:
    pd = pdmod()
    root = cfg.root
    inv = pd.DataFrame([dataclasses.asdict(x) for x in inventory_rows])
    geo = pd.DataFrame([dataclasses.asdict(x) for x in geometry_rows])
    dig = pd.DataFrame([dataclasses.asdict(x) for x in digest_rows])
    rd = pd.DataFrame(list(rd_rows))
    var = pd.DataFrame([dataclasses.asdict(x) for x in variants])
    dq = pd.DataFrame(list(direct_quant_rows))

    lines = [
        f"# ANT Open-Box Digestion Report: `{cfg.model_id}`",
        "",
        f"Generated: {utc_now()}",
        "",
        "## Experiment contract",
        "",
        "Every unique parameter tensor was inventoried and assigned a codec. Every `Linear` weight was structurally decomposed into reusable rank-one trails. Activation geometry was sampled from teacher-selected calibration texts. End-to-end variants were executed through factorized ANT linear operators and compared with the original teacher.",
        "",
        "A fast decomposition is not treated as proof of a full experiment: the report includes layer count, candidate ranks, decomposition time, probe errors, activation errors, behavioural fidelity, perplexity, generation throughput, and storage/MAC accounting.",
        "",
        "## Environment",
        "",
        "```json",
        json.dumps(environment, ensure_ascii=False, indent=2, default=json_default),
        "```",
        "",
        "## Result matrix",
        "",
        markdown_table(var),
        "",
        "## Tensor inventory summary",
        "",
    ]
    if not inv.empty:
        summary = (
            inv[inv["unique_storage"]]
            .groupby(["tensor_role", "codec"], dropna=False)
            .agg(tensors=("canonical_name", "count"), parameters=("numel", "sum"), source_bytes=("source_bytes", "sum"))
            .reset_index()
        )
        lines += [markdown_table(summary), ""]
    lines += ["## Geometry summary", ""]
    if not geo.empty:
        cols = [
            "module_name",
            "vectors",
            "input_dim",
            "effective_rank",
            "stable_rank",
            "top1_variance_fraction",
            "top8_variance_fraction",
            "diagonal_condition_proxy",
        ]
        lines += [markdown_table(geo[cols].sort_values("effective_rank", ascending=False), max_rows=40), ""]
    lines += ["## Structural digestion", ""]
    if not dig.empty:
        cols = [
            "module_name",
            "in_features",
            "out_features",
            "candidate_rank",
            "decomposition",
            "decomposition_seconds",
            "candidate_energy_fraction",
            "failure",
        ]
        lines += [markdown_table(dig[cols], max_rows=200), ""]
    lines += ["## Layer rate-distortion", ""]
    if not rd.empty:
        agg = (
            rd.groupby(["method", "rank_ratio"])
            .agg(
                layers=("module_name", "count"),
                payload_bytes=("payload_bytes", "sum"),
                source_bytes=("source_bytes", "sum"),
                probe_error=("random_probe_relative_error", "mean"),
                activation_error=("activation_relative_error", "mean"),
            )
            .reset_index()
        )
        agg["compression"] = agg["source_bytes"] / agg["payload_bytes"]
        lines += [markdown_table(agg), ""]
    lines += ["## Direct quantization audit", ""]
    if not dq.empty:
        agg = (
            dq.groupby(["role", "bits"])
            .agg(tensors=("name", "count"), bytes=("bytes", "sum"), relative_rmse=("relative_rmse", "mean"), cosine=("cosine", "mean"))
            .reset_index()
        )
        lines += [markdown_table(agg), ""]

    atomic_write_text(root / "REPORT.md", "\n".join(lines))
    atomic_write_text(root / "REPORT.html", "<html><meta charset='utf-8'><body>" + "\n".join(
        [
            f"<h1>ANT Open-Box Digestion Report: {html.escape(cfg.model_id)}</h1>",
            "<h2>Result matrix</h2>",
            var.to_html(index=False, escape=True) if not var.empty else "<p>No variants completed.</p>",
            "<h2>Geometry</h2>",
            geo.to_html(index=False, escape=True) if not geo.empty else "<p>No geometry.</p>",
            "<h2>Layer rate-distortion</h2>",
            rd.to_html(index=False, escape=True) if not rd.empty else "<p>No layer results.</p>",
        ]
    ) + "</body></html>")

    # Optional plots.
    try:
        mpl = require_module("matplotlib.pyplot", "matplotlib")
        if not var.empty and var["perplexity"].notna().any():
            plot = var[var["perplexity"].notna()].copy()
            fig = mpl.figure(figsize=(9, 6))
            mpl.scatter(plot["estimated_payload_bytes"] / (1024**3), plot["perplexity"])
            for _, row in plot.iterrows():
                mpl.annotate(row["variant"], (row["estimated_payload_bytes"] / (1024**3), row["perplexity"]), fontsize=7)
            mpl.xlabel("Estimated payload (GiB)")
            mpl.ylabel("Perplexity")
            mpl.title("ANT rate-distortion")
            mpl.tight_layout()
            fig.savefig(root / "rate_distortion.png", dpi=180)
            mpl.close(fig)
        if not rd.empty:
            agg = rd.groupby(["method", "rank_ratio"])["activation_relative_error"].mean().reset_index()
            fig = mpl.figure(figsize=(8, 5))
            for method, group in agg.groupby("method"):
                mpl.plot(group["rank_ratio"], group["activation_relative_error"], marker="o", label=method)
            mpl.xlabel("Rank ratio")
            mpl.ylabel("Mean activation-relative layer error")
            mpl.legend()
            mpl.tight_layout()
            fig.savefig(root / "layer_activation_error.png", dpi=180)
            mpl.close(fig)
    except Exception:
        pass


# -----------------------------------------------------------------------------
# Main experiment controller
# -----------------------------------------------------------------------------


class ANTExperiment:
    def __init__(self, cfg: ANTConfig) -> None:
        self.cfg = cfg
        self.root = cfg.root
        self.root.mkdir(parents=True, exist_ok=True)
        self.logger = EventLogger(self.root, cfg.verbose)
        self.device = choose_device(cfg.device)
        self.dtype = choose_dtype(self.device, cfg.dtype)
        self.inventory_rows: list[TensorInventoryRow] = []
        self.geometry_rows: list[GeometrySummary] = []
        self.digest_rows: list[LayerDigestSummary] = []
        self.rd_rows: list[dict[str, Any]] = []
        self.direct_quant_rows: list[dict[str, Any]] = []
        self.variant_rows: list[VariantResult] = []
        self.generation_rows: list[dict[str, Any]] = []
        self.environment = self.collect_environment()
        atomic_write_json(self.root / "config.json", dataclasses.asdict(cfg))
        atomic_write_json(self.root / "environment.json", self.environment)
        atomic_write_json(self.root / "ant_primitives_audit.json", ant_primitives_audit(cfg.seed))

    def collect_environment(self) -> dict[str, Any]:
        torch = torchmod()
        np = npmod()
        tr = TP["transformers"]
        psutil = TP["psutil"]
        return {
            "time": utc_now(),
            "platform": platform.platform(),
            "machine": platform.machine(),
            "python": sys.version,
            "numpy": np.__version__,
            "torch": torch.__version__,
            "transformers": tr.__version__,
            "device": self.device,
            "dtype": str(self.dtype),
            "mps_available": bool(hasattr(torch.backends, "mps") and torch.backends.mps.is_available()),
            "cuda_available": bool(torch.cuda.is_available()),
            "physical_memory_bytes": int(psutil.virtual_memory().total),
            "cpu_count": psutil.cpu_count(logical=True),
        }

    def write_incremental(self) -> None:
        dataframe_write(self.inventory_rows, self.root / "tensor_inventory.csv")
        dataframe_write(self.geometry_rows, self.root / "layer_geometry.csv")
        dataframe_write(self.digest_rows, self.root / "layer_digest.csv")
        dataframe_write(self.rd_rows, self.root / "layer_rate_distortion.csv")
        dataframe_write(self.direct_quant_rows, self.root / "direct_quant_audit.csv")
        dataframe_write(self.variant_rows, self.root / "results_matrix.csv")
        dataframe_write(self.generation_rows, self.root / "generation_outputs.csv")

    def direct_quantization_audit(self, model: Any) -> None:
        modules = dict(model.named_modules())
        seen: set[tuple[int, int, int, str]] = set()
        with StageTimer(self.logger, "direct_quant_audit"):
            for name, p in named_parameters_with_aliases(model):
                key = storage_key(p)
                if key in seen:
                    continue
                seen.add(key)
                module_name = name.rsplit(".", 1)[0] if "." in name else ""
                role = tensor_role(name, modules.get(module_name, model), p)
                for bits in self.cfg.direct_quant_bits:
                    row = direct_quant_audit(name, p, bits, role)
                    self.direct_quant_rows.append(row)
        self.write_incremental()

    def run(self) -> None:
        cfg = self.cfg
        set_seed(cfg.seed)
        self.logger.emit("experiment_start", model=cfg.model_id, output=str(self.root), device=self.device)
        model = tokenizer = None
        try:
            model, tokenizer = load_model_and_tokenizer(cfg, self.device, self.dtype, self.logger)
            self.inventory_rows, unique_source_bytes, logical_bytes = inventory_model(model)
            dataframe_write(self.inventory_rows, self.root / "tensor_inventory.csv")
            self.logger.emit(
                "inventory_complete",
                tensors=len(self.inventory_rows),
                unique_source_bytes=unique_source_bytes,
                logical_bytes=logical_bytes,
                unique_source_human=human_bytes(unique_source_bytes),
            )

            # Direct quantization is a complete structural baseline for every tensor.
            self.direct_quantization_audit(model)

            candidates = get_candidate_texts(cfg, self.logger)
            candidate_rows, selected_texts, _ = score_calibration_candidates(
                model, tokenizer, candidates, cfg, self.device, self.logger
            )
            dataframe_write(candidate_rows, self.root / "calibration_candidates.csv")
            with (self.root / "selected_calibration.jsonl").open("w", encoding="utf-8") as f:
                for idx, text in enumerate(selected_texts):
                    f.write(json.dumps({"id": idx, "text": text}, ensure_ascii=False) + "\n")

            fidelity_cache = collect_teacher_fidelity_cache(
                model, tokenizer, selected_texts, cfg, self.device, self.logger
            )
            torch = torchmod()
            torch.save(fidelity_cache, self.root / "teacher_fidelity_cache.pt")
            eval_tokens = prepare_eval_token_stream(tokenizer, cfg, self.logger)
            torch.save(eval_tokens, self.root / "eval_tokens.pt")

            teacher_nll, teacher_ppl = evaluate_perplexity(
                model, eval_tokens, cfg, self.device, self.logger, "teacher"
            )
            gen_metrics, gen_rows = generation_benchmark(
                model, tokenizer, BUILTIN_BENCHMARK_PROMPTS, cfg, self.device, self.logger, "teacher"
            )
            self.generation_rows.extend(gen_rows)
            source_bytes = unique_source_bytes
            teacher_result = VariantResult(
                variant="teacher",
                method="dense",
                rank_ratio=None,
                quant_bits=int(model.get_input_embeddings().weight.element_size() * 8),
                residual_policy="full",
                model_id=cfg.model_id,
                source_parameter_bytes=source_bytes,
                estimated_payload_bytes=source_bytes,
                compression_vs_source=1.0,
                theoretical_dense_macs=float("nan"),
                theoretical_ant_macs=float("nan"),
                theoretical_mac_ratio=1.0,
                perplexity=teacher_ppl,
                nll=teacher_nll,
                fidelity_kl=0.0,
                fidelity_top1_agreement=1.0,
                fidelity_logit_mse=0.0,
                fidelity_cosine=1.0,
                generation_tokens_per_second=gen_metrics["generation_tokens_per_second"],
                generation_seconds=gen_metrics["generation_seconds"],
                first_token_seconds=gen_metrics["first_token_seconds"],
                peak_rss_bytes=process_memory().get("rss_bytes"),
                device_allocated_bytes=process_memory().get("mps_allocated_bytes", process_memory().get("cuda_allocated_bytes")),
                mean_layer_probe_error=0.0,
                mean_layer_activation_error=0.0,
                notes="Original open-weight teacher.",
            )
            self.variant_rows.append(teacher_result)
            self.write_incremental()

            # Collect input geometry for every Linear module.
            activations, gradients, self.geometry_rows = collect_geometry(
                model, tokenizer, selected_texts, cfg, self.device, self.logger
            )
            dataframe_write(self.geometry_rows, self.root / "layer_geometry.csv")
            act_dir = self.root / "digest" / "activations"
            act_dir.mkdir(parents=True, exist_ok=True)
            for name, X in activations.items():
                torch.save(X, act_dir / f"{slugify(name)}.pt")
            grad_dir = self.root / "digest" / "gradients"
            grad_dir.mkdir(parents=True, exist_ok=True)
            for name, G in gradients.items():
                torch.save(G, grad_dir / f"{slugify(name)}.pt")

            # End-to-end dense fake-quant baselines. The model is reloaded after
            # every bit-width so the next experiment starts from original weights.
            for direct_idx, bits in enumerate(cfg.runtime_direct_quant_bits):
                model.to("cpu")
                clear_device_cache(self.device)
                fake_quantize_model_inplace(model, bits, self.logger)
                model.to(self.device)
                synchronize(self.device)
                variant = f"direct_fakequant_b{bits}"
                nll, ppl = evaluate_perplexity(model, eval_tokens, cfg, self.device, self.logger, variant)
                fidelity = evaluate_fidelity(model, tokenizer, fidelity_cache, cfg, self.device, self.logger, variant)
                gen_metrics, gen_rows = generation_benchmark(
                    model, tokenizer, BUILTIN_BENCHMARK_PROMPTS, cfg, self.device, self.logger, variant
                )
                self.generation_rows.extend(gen_rows)
                estimated_payload = sum(int(r["bytes"]) for r in self.direct_quant_rows if int(r["bits"]) == bits)
                mem = process_memory()
                self.variant_rows.append(VariantResult(
                    variant=variant, method="direct_fakequant", rank_ratio=None, quant_bits=bits,
                    residual_policy="dense_direct", model_id=cfg.model_id,
                    source_parameter_bytes=source_bytes, estimated_payload_bytes=estimated_payload,
                    compression_vs_source=source_bytes / max(1, estimated_payload),
                    theoretical_dense_macs=float("nan"), theoretical_ant_macs=float("nan"),
                    theoretical_mac_ratio=1.0, perplexity=ppl, nll=nll,
                    fidelity_kl=fidelity["fidelity_kl"],
                    fidelity_top1_agreement=fidelity["fidelity_top1_agreement"],
                    fidelity_logit_mse=fidelity["fidelity_logit_mse"],
                    fidelity_cosine=fidelity["fidelity_cosine"],
                    generation_tokens_per_second=gen_metrics["generation_tokens_per_second"],
                    generation_seconds=gen_metrics["generation_seconds"],
                    first_token_seconds=gen_metrics["first_token_seconds"],
                    peak_rss_bytes=mem.get("rss_bytes"),
                    device_allocated_bytes=mem.get("mps_allocated_bytes", mem.get("cuda_allocated_bytes")),
                    mean_layer_probe_error=None, mean_layer_activation_error=None,
                    notes="Dense fake-quant fidelity baseline; weights execute dequantized, so speed is not packed-kernel speed.",
                ))
                self.write_incremental()
                del model
                clear_device_cache(self.device)
                model, reloaded_tokenizer = load_model_and_tokenizer(cfg, "cpu", self.dtype, self.logger)
                del reloaded_tokenizer

            # Digestion uses CPU float32 working copies, one matrix at a time.
            clear_device_cache(self.device)
            self.digest_rows = digest_all_linear_layers(
                model, activations, gradients, self.geometry_rows, cfg, self.logger
            )
            dataframe_write(self.digest_rows, self.root / "layer_digest.csv")
            self.rd_rows = layer_rate_distortion_rows(model, activations, gradients, cfg, self.logger)
            dataframe_write(self.rd_rows, self.root / "layer_rate_distortion.csv")

            # Replace every successfully digested Linear layer with an executable
            # factorized ANT layer. The original dense linear weights are released.
            replacements = replace_linears_with_ant(model, cfg, self.logger)
            del activations, gradients
            gc.collect()
            non_linear_payload = non_linear_payload_from_inventory(self.inventory_rows, bits=cfg.trail_quant_bits)

            model.to(self.device)
            synchronize(self.device)
            self.logger.emit("ant_runtime_ready", replaced_linears=len(replacements))

            for method in cfg.runtime_methods:
                for ratio in cfg.rank_ratios:
                    variant = f"ant_{method}_r{ratio:g}_b{cfg.trail_quant_bits}"
                    result_path = self.root / "variants" / f"{slugify(variant)}.json"
                    if cfg.resume and result_path.exists():
                        row = VariantResult(**json.loads(result_path.read_text(encoding="utf-8")))
                        self.variant_rows.append(row)
                        self.logger.emit("variant_resume", variant=variant)
                        continue
                    layers, linear_payload, dense_macs, ant_macs = set_ant_variant(model, method, ratio, cfg)
                    estimated_payload = int(non_linear_payload + linear_payload)
                    clear_device_cache(self.device)
                    nll, ppl = evaluate_perplexity(model, eval_tokens, cfg, self.device, self.logger, variant)
                    fidelity = evaluate_fidelity(model, tokenizer, fidelity_cache, cfg, self.device, self.logger, variant)
                    gen_metrics, gen_rows = generation_benchmark(
                        model, tokenizer, BUILTIN_BENCHMARK_PROMPTS, cfg, self.device, self.logger, variant
                    )
                    self.generation_rows.extend(gen_rows)
                    probe_error, activation_error = aggregate_layer_errors(self.rd_rows, method, ratio)
                    mem = process_memory()
                    row = VariantResult(
                        variant=variant,
                        method=method,
                        rank_ratio=ratio,
                        quant_bits=cfg.trail_quant_bits,
                        residual_policy=cfg.residual_policy,
                        model_id=cfg.model_id,
                        source_parameter_bytes=source_bytes,
                        estimated_payload_bytes=estimated_payload,
                        compression_vs_source=source_bytes / max(1, estimated_payload),
                        theoretical_dense_macs=dense_macs,
                        theoretical_ant_macs=ant_macs,
                        theoretical_mac_ratio=dense_macs / max(1.0, ant_macs),
                        perplexity=ppl,
                        nll=nll,
                        fidelity_kl=fidelity["fidelity_kl"],
                        fidelity_top1_agreement=fidelity["fidelity_top1_agreement"],
                        fidelity_logit_mse=fidelity["fidelity_logit_mse"],
                        fidelity_cosine=fidelity["fidelity_cosine"],
                        generation_tokens_per_second=gen_metrics["generation_tokens_per_second"],
                        generation_seconds=gen_metrics["generation_seconds"],
                        first_token_seconds=gen_metrics["first_token_seconds"],
                        peak_rss_bytes=mem.get("rss_bytes"),
                        device_allocated_bytes=mem.get("mps_allocated_bytes", mem.get("cuda_allocated_bytes")),
                        mean_layer_probe_error=probe_error,
                        mean_layer_activation_error=activation_error,
                        notes=f"Executable ANT runtime with {layers} factorized Linear layers.",
                    )
                    result_path.parent.mkdir(parents=True, exist_ok=True)
                    atomic_write_json(result_path, dataclasses.asdict(row))
                    self.variant_rows.append(row)
                    self.write_incremental()

            if cfg.save_student_state:
                with StageTimer(self.logger, "save_student_state"):
                    torch.save(model.state_dict(), self.root / "ant_student_runtime_state.pt")

            self.write_incremental()
            generate_report(
                cfg,
                self.inventory_rows,
                self.geometry_rows,
                self.digest_rows,
                self.rd_rows,
                self.variant_rows,
                self.direct_quant_rows,
                self.environment,
            )
            self.write_manifest()
            self.logger.emit("experiment_complete", variants=len(self.variant_rows), report=str(self.root / "REPORT.md"))
        finally:
            if model is not None:
                del model
            if tokenizer is not None:
                del tokenizer
            clear_device_cache(self.device)

    def write_manifest(self) -> None:
        lines = []
        for path in sorted(self.root.rglob("*")):
            if path.is_file() and path.name != "MANIFEST.sha256":
                with contextlib.suppress(Exception):
                    lines.append(f"{sha256_file(path)}  {path.relative_to(self.root)}")
        atomic_write_text(self.root / "MANIFEST.sha256", "\n".join(lines) + "\n")


# -----------------------------------------------------------------------------
# Self-test
# -----------------------------------------------------------------------------


def run_self_test(output_dir: str) -> None:
    torch = torchmod()
    root = Path(output_dir).resolve()
    root.mkdir(parents=True, exist_ok=True)
    set_seed(7)
    W = torch.randn(96, 64)
    X = torch.randn(32, 64)
    U, S, Vh, method = randomized_svd(W, 24, 8, 1, 7, 1000, 1024)
    order, utility = compute_geometry_order(S, Vh, X, U, torch.randn(16, 96))
    e_svd = factor_activation_error(W, U, S, Vh, torch.arange(12), X)
    e_geo = factor_activation_error(W, U, S, Vh, order[:12], X)
    ANTLinear = make_ant_linear_class()
    layer = ANTLinear(64, 96, U.half(), S.half(), Vh.half(), order, None, "toy", 8)
    layer.set_variant("svd", 12)
    y = layer(X.half()).float()
    expected = (X @ Vh[:12].T * S[:12]) @ U[:, :12].T
    max_diff = float((y - expected).abs().max().item())
    result = {
        "ant_primitives": ant_primitives_audit(7),
        "randomized_svd_method": method,
        "svd_activation_error": e_svd,
        "geometry_activation_error": e_geo,
        "runtime_max_difference": max_diff,
        "passed": bool(max_diff < 0.02 and math.isfinite(float(e_svd)) and math.isfinite(float(e_geo))),
    }
    atomic_write_json(root / "self_test.json", result)
    print(json.dumps(result, indent=2))
    if not result["passed"]:
        raise SystemExit(2)


# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------


def parse_args() -> ANTConfig:
    p = argparse.ArgumentParser(
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        description="Download and fully audit/digest one open-weight language model with ANT trails and activation geometry.",
    )
    p.add_argument("--model", dest="model_id", default="Qwen/Qwen2.5-3B-Instruct")
    p.add_argument("--revision", default=None)
    p.add_argument("--output-dir", default="ant_open_model_report")
    p.add_argument("--cache-dir", default=None)
    p.add_argument("--device", choices=["auto", "cpu", "mps", "cuda"], default="auto")
    p.add_argument("--dtype", choices=["auto", "float32", "float16", "bfloat16"], default="auto")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--trust-remote-code", action="store_true")

    p.add_argument("--calibration-candidates", type=int, default=48)
    p.add_argument("--calibration-select", type=int, default=12)
    p.add_argument("--calibration-seq-len", type=int, default=192)
    p.add_argument("--calibration-dataset", choices=["wikitext", "builtin"], default="wikitext")
    p.add_argument("--uncertain-positions", type=int, default=96)
    p.add_argument("--geometry-vectors-per-layer", type=int, default=32)
    p.add_argument("--geometry-vectors-per-call", type=int, default=4)
    p.add_argument("--gradient-geometry", action=argparse.BooleanOptionalAction, default=True)
    p.add_argument("--gradient-geometry-texts", type=int, default=1)
    p.add_argument("--gradient-geometry-seq-len", type=int, default=64)
    p.add_argument("--gradient-vectors-per-layer", type=int, default=16)

    p.add_argument("--rank-ratios", nargs="+", type=float, default=[0.05, 0.10, 0.20])
    p.add_argument("--rank-cap", type=int, default=256)
    p.add_argument("--candidate-rank-multiplier", type=float, default=1.5)
    p.add_argument("--svd-oversample", type=int, default=16)
    p.add_argument("--svd-power-iterations", type=int, default=1)
    p.add_argument("--exact-svd-max-elements", type=int, default=2_000_000)
    p.add_argument("--decomposition-chunk-rows", type=int, default=4096)
    p.add_argument("--trail-quant-bits", type=int, choices=[4, 8, 16], default=8)
    p.add_argument("--direct-quant-bits", nargs="+", type=int, choices=[4, 8], default=[8, 4])
    p.add_argument("--runtime-direct-quant-bits", nargs="+", type=int, choices=[4, 8], default=[8, 4])
    p.add_argument("--runtime-methods", nargs="+", choices=["svd", "geometry"], default=["svd", "geometry"])

    p.add_argument("--residual-policy", choices=["none", "sparse_int8"], default="none")
    p.add_argument("--residual-density", type=float, default=0.001)

    p.add_argument("--eval-tokens", type=int, default=4096)
    p.add_argument("--eval-seq-len", type=int, default=256)
    p.add_argument("--eval-stride", type=int, default=256)
    p.add_argument("--generation-max-new-tokens", type=int, default=96)
    p.add_argument("--benchmark-prompts", type=int, default=8)
    p.add_argument("--fidelity-topk", type=int, default=64)

    p.add_argument("--save-digest", action=argparse.BooleanOptionalAction, default=True)
    p.add_argument("--save-student-state", action="store_true")
    p.add_argument("--resume", action=argparse.BooleanOptionalAction, default=True)
    p.add_argument("--quiet", action="store_true")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()

    ratios = tuple(sorted(set(float(x) for x in args.rank_ratios)))
    if any(x <= 0 or x > 1 for x in ratios):
        p.error("Every --rank-ratios value must be in (0, 1].")
    if args.rank_cap <= 0:
        p.error("--rank-cap must be positive")
    if not (0 <= args.residual_density <= 1):
        p.error("--residual-density must be between 0 and 1")

    return ANTConfig(
        model_id=args.model_id,
        revision=args.revision,
        output_dir=args.output_dir,
        cache_dir=args.cache_dir,
        device=args.device,
        dtype=args.dtype,
        seed=args.seed,
        trust_remote_code=args.trust_remote_code,
        calibration_candidates=args.calibration_candidates,
        calibration_select=args.calibration_select,
        calibration_seq_len=args.calibration_seq_len,
        calibration_dataset=args.calibration_dataset,
        uncertain_positions=args.uncertain_positions,
        geometry_vectors_per_layer=args.geometry_vectors_per_layer,
        geometry_vectors_per_call=args.geometry_vectors_per_call,
        gradient_geometry=args.gradient_geometry,
        gradient_geometry_texts=args.gradient_geometry_texts,
        gradient_geometry_seq_len=args.gradient_geometry_seq_len,
        gradient_vectors_per_layer=args.gradient_vectors_per_layer,
        rank_ratios=ratios,
        rank_cap=args.rank_cap,
        candidate_rank_multiplier=args.candidate_rank_multiplier,
        svd_oversample=args.svd_oversample,
        svd_power_iterations=args.svd_power_iterations,
        exact_svd_max_elements=args.exact_svd_max_elements,
        decomposition_chunk_rows=args.decomposition_chunk_rows,
        trail_quant_bits=args.trail_quant_bits,
        direct_quant_bits=tuple(args.direct_quant_bits),
        runtime_direct_quant_bits=tuple(args.runtime_direct_quant_bits),
        runtime_methods=tuple(args.runtime_methods),
        residual_policy=args.residual_policy,
        residual_density=args.residual_density,
        eval_tokens=args.eval_tokens,
        eval_seq_len=args.eval_seq_len,
        eval_stride=args.eval_stride,
        generation_max_new_tokens=args.generation_max_new_tokens,
        benchmark_prompts=args.benchmark_prompts,
        fidelity_topk=args.fidelity_topk,
        save_digest=args.save_digest,
        save_student_state=args.save_student_state,
        resume=args.resume,
        verbose=not args.quiet,
        self_test=args.self_test,
    )


def main() -> None:
    global TP
    cfg = parse_args()
    TP = load_third_party(full=not cfg.self_test)
    if cfg.self_test:
        run_self_test(cfg.output_dir)
        return
    experiment = ANTExperiment(cfg)
    experiment.run()


if __name__ == "__main__":
    main()
