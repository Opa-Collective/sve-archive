# Public CIFAR / DeepSeek Run Status

A local macOS command executed the tangent-path and Queen-codebook branches and issued all twelve deterministic prompts to `deepseek-r1:1.5b` through Ollama. The retained log does not include the resulting functional score CSV or a completed GGUF tensor low-rank report; therefore ANT 2.0 does not claim a DeepSeek score or executable structural digestion result.

The CIFAR branch began downloading CIFAR-10 but did not reach teacher evaluation in the retained log. The Python environment also reported a NumPy ABI mismatch: NumPy 2.2.6 was combined with PyTorch/ONNX Runtime modules built against NumPy 1.x. The runner includes the evaluation protocol, but completed CIFAR results are not part of this distribution.

This status is intentionally included to distinguish code availability and partial execution from empirical evidence.
