# `p293.2` Householder-panel comparison on evo2

- Candidate revision: `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` (`bench/143-panel-comparison`)
- Baseline revision: `5076ababa459e035bd5e35bde6c07a1ae0c6f977` (`main` at branch cut, v0.17.1; `HH143_APPROACH=control` runs the existing panel inside the candidate binary)
- Current `main`: `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`; the branch does **not** contain current `main`.

Baseline is `HH143_APPROACH=control` for the same shape, dtype, thread count and metric;
candidate is the named approach. `ratio = baseline / candidate` (>1 means the candidate is faster).

## Per-row medians

| Candidate revision (40-hex) | Baseline revision (40-hex) | Cell | Job ID | Host | nproc --all | Measured MHz | Threads | Approach | Shape | Dtype | Metric | Baseline (ms) | Candidate (ms) | Ratio | Status |
|---|---|---|---:|---|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-1T` | 4633 | EVO-X2 | 16 | 2977.7 | 1 | `control` | 4096x256 | `c64` | `panel` | 5.798 | 5.798 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-1T` | 4633 | EVO-X2 | 16 | 2977.7 | 1 | `control` | 4096x256 | `c64` | `whole` | 32.974 | 32.974 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-4T` | 4634 | EVO-X2 | 16 | 2977.1 | 4 | `control` | 4096x256 | `c64` | `panel` | 3.294 | 3.294 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-4T` | 4634 | EVO-X2 | 16 | 2977.1 | 4 | `control` | 4096x256 | `c64` | `whole` | 10.822 | 10.822 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-8T` | 4635 | EVO-X2 | 16 | 2997.7 | 8 | `control` | 4096x256 | `c64` | `panel` | 3.088 | 3.088 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-8T` | 4635 | EVO-X2 | 16 | 2997.7 | 8 | `control` | 4096x256 | `c64` | `whole` | 7.644 | 7.644 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-16T` | 4636 | EVO-X2 | 16 | 2962.4 | 16 | `control` | 4096x256 | `c64` | `panel` | 4.220 | 4.220 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-c64-16T` | 4636 | EVO-X2 | 16 | 2962.4 | 16 | `control` | 4096x256 | `c64` | `whole` | 8.692 | 8.692 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-1T` | 4637 | EVO-X2 | 16 | 2975.9 | 1 | `blocked` | 4096x256 | `c64` | `panel` | 5.798 | 4.994 | 1.1611 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-1T` | 4637 | EVO-X2 | 16 | 2975.9 | 1 | `blocked` | 4096x256 | `c64` | `whole` | 32.974 | 31.975 | 1.0312 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-4T` | 4638 | EVO-X2 | 16 | 2978.8 | 4 | `blocked` | 4096x256 | `c64` | `panel` | 3.294 | 3.918 | 0.8408 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-4T` | 4638 | EVO-X2 | 16 | 2978.8 | 4 | `blocked` | 4096x256 | `c64` | `whole` | 10.822 | 11.443 | 0.9457 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-8T` | 4639 | EVO-X2 | 16 | 2981.9 | 8 | `blocked` | 4096x256 | `c64` | `panel` | 3.088 | 3.720 | 0.8303 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-8T` | 4639 | EVO-X2 | 16 | 2981.9 | 8 | `blocked` | 4096x256 | `c64` | `whole` | 7.644 | 8.172 | 0.9353 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-16T` | 4640 | EVO-X2 | 16 | 2968.7 | 16 | `blocked` | 4096x256 | `c64` | `panel` | 4.220 | 4.488 | 0.9404 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-c64-16T` | 4640 | EVO-X2 | 16 | 2968.7 | 16 | `blocked` | 4096x256 | `c64` | `whole` | 8.692 | 8.792 | 0.9886 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-1T` | 4641 | EVO-X2 | 16 | 2979.1 | 1 | `recursive` | 4096x256 | `c64` | `panel` | 5.798 | 5.070 | 1.1436 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-1T` | 4641 | EVO-X2 | 16 | 2979.1 | 1 | `recursive` | 4096x256 | `c64` | `whole` | 32.974 | 32.015 | 1.0299 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-4T` | 4642 | EVO-X2 | 16 | 2977.3 | 4 | `recursive` | 4096x256 | `c64` | `panel` | 3.294 | 4.205 | 0.7833 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-4T` | 4642 | EVO-X2 | 16 | 2977.3 | 4 | `recursive` | 4096x256 | `c64` | `whole` | 10.822 | 11.725 | 0.9229 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-8T` | 4643 | EVO-X2 | 16 | 2992.3 | 8 | `recursive` | 4096x256 | `c64` | `panel` | 3.088 | 4.076 | 0.7578 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-8T` | 4643 | EVO-X2 | 16 | 2992.3 | 8 | `recursive` | 4096x256 | `c64` | `whole` | 7.644 | 8.545 | 0.8945 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-16T` | 4644 | EVO-X2 | 16 | 2964.4 | 16 | `recursive` | 4096x256 | `c64` | `panel` | 4.220 | 4.831 | 0.8736 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-c64-16T` | 4644 | EVO-X2 | 16 | 2964.4 | 16 | `recursive` | 4096x256 | `c64` | `whole` | 8.692 | 9.172 | 0.9477 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-1T` | 4645 | EVO-X2 | 16 | 2982.9 | 1 | `coarse` | 4096x256 | `c64` | `panel` | 5.798 | 5.802 | 0.9993 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-1T` | 4645 | EVO-X2 | 16 | 2982.9 | 1 | `coarse` | 4096x256 | `c64` | `whole` | 32.974 | 32.505 | 1.0144 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-4T` | 4646 | EVO-X2 | 16 | 2975.8 | 4 | `coarse` | 4096x256 | `c64` | `panel` | 3.294 | 4.509 | 0.7305 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-4T` | 4646 | EVO-X2 | 16 | 2975.8 | 4 | `coarse` | 4096x256 | `c64` | `whole` | 10.822 | 12.068 | 0.8967 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-8T` | 4647 | EVO-X2 | 16 | 2986.0 | 8 | `coarse` | 4096x256 | `c64` | `panel` | 3.088 | 4.545 | 0.6796 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-8T` | 4647 | EVO-X2 | 16 | 2986.0 | 8 | `coarse` | 4096x256 | `c64` | `whole` | 7.644 | 9.125 | 0.8377 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-16T` | 4648 | EVO-X2 | 16 | 2963.1 | 16 | `coarse` | 4096x256 | `c64` | `panel` | 4.220 | 5.456 | 0.7734 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-c64-16T` | 4648 | EVO-X2 | 16 | 2963.1 | 16 | `coarse` | 4096x256 | `c64` | `whole` | 8.692 | 9.960 | 0.8727 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-1T` | 4649 | EVO-X2 | 16 | 2978.1 | 1 | `control` | 4096x256 | `f64` | `panel` | 2.697 | 2.697 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-1T` | 4649 | EVO-X2 | 16 | 2978.1 | 1 | `control` | 4096x256 | `f64` | `whole` | 10.477 | 10.477 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-4T` | 4650 | EVO-X2 | 16 | 2988.3 | 4 | `control` | 4096x256 | `f64` | `panel` | 1.830 | 1.830 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-4T` | 4650 | EVO-X2 | 16 | 2988.3 | 4 | `control` | 4096x256 | `f64` | `whole` | 4.233 | 4.233 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-8T` | 4651 | EVO-X2 | 16 | 2994.9 | 8 | `control` | 4096x256 | `f64` | `panel` | 1.847 | 1.847 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-8T` | 4651 | EVO-X2 | 16 | 2994.9 | 8 | `control` | 4096x256 | `f64` | `whole` | 3.383 | 3.383 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-16T` | 4652 | EVO-X2 | 16 | 2976.4 | 16 | `control` | 4096x256 | `f64` | `panel` | 2.626 | 2.626 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-4096-f64-16T` | 4652 | EVO-X2 | 16 | 2976.4 | 16 | `control` | 4096x256 | `f64` | `whole` | 4.109 | 4.109 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-1T` | 4653 | EVO-X2 | 16 | 2976.4 | 1 | `blocked` | 4096x256 | `f64` | `panel` | 2.697 | 2.109 | 1.2789 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-1T` | 4653 | EVO-X2 | 16 | 2976.4 | 1 | `blocked` | 4096x256 | `f64` | `whole` | 10.477 | 9.723 | 1.0775 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-4T` | 4654 | EVO-X2 | 16 | 2985.3 | 4 | `blocked` | 4096x256 | `f64` | `panel` | 1.830 | 2.082 | 0.8791 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-4T` | 4654 | EVO-X2 | 16 | 2985.3 | 4 | `blocked` | 4096x256 | `f64` | `whole` | 4.233 | 4.497 | 0.9412 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-8T` | 4655 | EVO-X2 | 16 | 2996.4 | 8 | `blocked` | 4096x256 | `f64` | `panel` | 1.847 | 2.064 | 0.8948 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-8T` | 4655 | EVO-X2 | 16 | 2996.4 | 8 | `blocked` | 4096x256 | `f64` | `whole` | 3.383 | 3.597 | 0.9406 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-16T` | 4656 | EVO-X2 | 16 | 2963.0 | 16 | `blocked` | 4096x256 | `f64` | `panel` | 2.626 | 2.731 | 0.9615 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-4096-f64-16T` | 4656 | EVO-X2 | 16 | 2963.0 | 16 | `blocked` | 4096x256 | `f64` | `whole` | 4.109 | 4.226 | 0.9722 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-1T` | 4657 | EVO-X2 | 16 | 2978.5 | 1 | `recursive` | 4096x256 | `f64` | `panel` | 2.697 | 2.148 | 1.2554 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-1T` | 4657 | EVO-X2 | 16 | 2978.5 | 1 | `recursive` | 4096x256 | `f64` | `whole` | 10.477 | 9.696 | 1.0805 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-4T` | 4658 | EVO-X2 | 16 | 2988.6 | 4 | `recursive` | 4096x256 | `f64` | `panel` | 1.830 | 2.159 | 0.8477 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-4T` | 4658 | EVO-X2 | 16 | 2988.6 | 4 | `recursive` | 4096x256 | `f64` | `whole` | 4.233 | 4.496 | 0.9414 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-8T` | 4659 | EVO-X2 | 16 | 2998.2 | 8 | `recursive` | 4096x256 | `f64` | `panel` | 1.847 | 2.118 | 0.8719 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-8T` | 4659 | EVO-X2 | 16 | 2998.2 | 8 | `recursive` | 4096x256 | `f64` | `whole` | 3.383 | 3.651 | 0.9265 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-16T` | 4660 | EVO-X2 | 16 | 2972.4 | 16 | `recursive` | 4096x256 | `f64` | `panel` | 2.626 | 2.880 | 0.9116 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-4096-f64-16T` | 4660 | EVO-X2 | 16 | 2972.4 | 16 | `recursive` | 4096x256 | `f64` | `whole` | 4.109 | 4.506 | 0.9120 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-1T` | 4661 | EVO-X2 | 16 | 2979.9 | 1 | `coarse` | 4096x256 | `f64` | `panel` | 2.697 | 2.701 | 0.9986 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-1T` | 4661 | EVO-X2 | 16 | 2979.9 | 1 | `coarse` | 4096x256 | `f64` | `whole` | 10.477 | 10.124 | 1.0348 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-4T` | 4662 | EVO-X2 | 16 | 2981.6 | 4 | `coarse` | 4096x256 | `f64` | `panel` | 1.830 | 2.156 | 0.8490 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-4T` | 4662 | EVO-X2 | 16 | 2981.6 | 4 | `coarse` | 4096x256 | `f64` | `whole` | 4.233 | 4.527 | 0.9350 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-8T` | 4663 | EVO-X2 | 16 | 2989.8 | 8 | `coarse` | 4096x256 | `f64` | `panel` | 1.847 | 2.195 | 0.8414 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-8T` | 4663 | EVO-X2 | 16 | 2989.8 | 8 | `coarse` | 4096x256 | `f64` | `whole` | 3.383 | 3.945 | 0.8575 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-16T` | 4664 | EVO-X2 | 16 | 2970.3 | 16 | `coarse` | 4096x256 | `f64` | `panel` | 2.626 | 2.914 | 0.9012 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-4096-f64-16T` | 4664 | EVO-X2 | 16 | 2970.3 | 16 | `coarse` | 4096x256 | `f64` | `whole` | 4.109 | 4.519 | 0.9094 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-1T` | 4665 | EVO-X2 | 16 | 2980.5 | 1 | `control` | 1024x256 | `c64` | `panel` | 1.325 | 1.325 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-1T` | 4665 | EVO-X2 | 16 | 2980.5 | 1 | `control` | 1024x256 | `c64` | `whole` | 7.711 | 7.711 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-4T` | 4666 | EVO-X2 | 16 | 2987.6 | 4 | `control` | 1024x256 | `c64` | `panel` | 1.152 | 1.152 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-4T` | 4666 | EVO-X2 | 16 | 2987.6 | 4 | `control` | 1024x256 | `c64` | `whole` | 3.021 | 3.021 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-8T` | 4667 | EVO-X2 | 16 | 2997.9 | 8 | `control` | 1024x256 | `c64` | `panel` | 1.222 | 1.222 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-8T` | 4667 | EVO-X2 | 16 | 2997.9 | 8 | `control` | 1024x256 | `c64` | `whole` | 2.379 | 2.379 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-16T` | 4668 | EVO-X2 | 16 | 2979.4 | 16 | `control` | 1024x256 | `c64` | `panel` | 1.633 | 1.633 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-c64-16T` | 4668 | EVO-X2 | 16 | 2979.4 | 16 | `control` | 1024x256 | `c64` | `whole` | 2.720 | 2.720 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-1T` | 4669 | EVO-X2 | 16 | 2978.5 | 1 | `blocked` | 1024x256 | `c64` | `panel` | 1.325 | 1.205 | 1.1000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-1T` | 4669 | EVO-X2 | 16 | 2978.5 | 1 | `blocked` | 1024x256 | `c64` | `whole` | 7.711 | 7.574 | 1.0181 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-4T` | 4670 | EVO-X2 | 16 | 2981.9 | 4 | `blocked` | 1024x256 | `c64` | `panel` | 1.152 | 1.187 | 0.9705 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-4T` | 4670 | EVO-X2 | 16 | 2981.9 | 4 | `blocked` | 1024x256 | `c64` | `whole` | 3.021 | 3.043 | 0.9928 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-8T` | 4671 | EVO-X2 | 16 | 2994.5 | 8 | `blocked` | 1024x256 | `c64` | `panel` | 1.222 | 1.196 | 1.0218 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-8T` | 4671 | EVO-X2 | 16 | 2994.5 | 8 | `blocked` | 1024x256 | `c64` | `whole` | 2.379 | 2.346 | 1.0143 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-16T` | 4672 | EVO-X2 | 16 | 2981.6 | 16 | `blocked` | 1024x256 | `c64` | `panel` | 1.633 | 1.533 | 1.0648 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-c64-16T` | 4672 | EVO-X2 | 16 | 2981.6 | 16 | `blocked` | 1024x256 | `c64` | `whole` | 2.720 | 2.620 | 1.0382 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-1T` | 4673 | EVO-X2 | 16 | 2984.4 | 1 | `recursive` | 1024x256 | `c64` | `panel` | 1.325 | 1.227 | 1.0806 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-1T` | 4673 | EVO-X2 | 16 | 2984.4 | 1 | `recursive` | 1024x256 | `c64` | `whole` | 7.711 | 7.578 | 1.0175 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-4T` | 4674 | EVO-X2 | 16 | 2976.6 | 4 | `recursive` | 1024x256 | `c64` | `panel` | 1.152 | 1.258 | 0.9156 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-4T` | 4674 | EVO-X2 | 16 | 2976.6 | 4 | `recursive` | 1024x256 | `c64` | `whole` | 3.021 | 3.123 | 0.9672 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-8T` | 4675 | EVO-X2 | 16 | 3000.6 | 8 | `recursive` | 1024x256 | `c64` | `panel` | 1.222 | 1.242 | 0.9833 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-8T` | 4675 | EVO-X2 | 16 | 3000.6 | 8 | `recursive` | 1024x256 | `c64` | `whole` | 2.379 | 2.391 | 0.9951 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-16T` | 4676 | EVO-X2 | 16 | 2983.9 | 16 | `recursive` | 1024x256 | `c64` | `panel` | 1.633 | 1.613 | 1.0123 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-c64-16T` | 4676 | EVO-X2 | 16 | 2983.9 | 16 | `recursive` | 1024x256 | `c64` | `whole` | 2.720 | 2.709 | 1.0040 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-1T` | 4677 | EVO-X2 | 16 | 2981.3 | 1 | `coarse` | 1024x256 | `c64` | `panel` | 1.325 | 1.317 | 1.0061 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-1T` | 4677 | EVO-X2 | 16 | 2981.3 | 1 | `coarse` | 1024x256 | `c64` | `whole` | 7.711 | 7.706 | 1.0007 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-4T` | 4678 | EVO-X2 | 16 | 2986.4 | 4 | `coarse` | 1024x256 | `c64` | `panel` | 1.152 | 1.315 | 0.8759 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-4T` | 4678 | EVO-X2 | 16 | 2986.4 | 4 | `coarse` | 1024x256 | `c64` | `whole` | 3.021 | 3.197 | 0.9447 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-8T` | 4679 | EVO-X2 | 16 | 2991.0 | 8 | `coarse` | 1024x256 | `c64` | `panel` | 1.222 | 1.341 | 0.9110 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-8T` | 4679 | EVO-X2 | 16 | 2991.0 | 8 | `coarse` | 1024x256 | `c64` | `whole` | 2.379 | 2.521 | 0.9439 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-16T` | 4680 | EVO-X2 | 16 | 2978.6 | 16 | `coarse` | 1024x256 | `c64` | `panel` | 1.633 | 1.736 | 0.9407 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-c64-16T` | 4680 | EVO-X2 | 16 | 2978.6 | 16 | `coarse` | 1024x256 | `c64` | `whole` | 2.720 | 2.836 | 0.9590 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-1T` | 4681 | EVO-X2 | 16 | 2979.4 | 1 | `control` | 1024x256 | `f64` | `panel` | 0.610 | 0.610 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-1T` | 4681 | EVO-X2 | 16 | 2979.4 | 1 | `control` | 1024x256 | `f64` | `whole` | 2.415 | 2.415 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-4T` | 4682 | EVO-X2 | 16 | 2990.4 | 4 | `control` | 1024x256 | `f64` | `panel` | 0.721 | 0.721 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-4T` | 4682 | EVO-X2 | 16 | 2990.4 | 4 | `control` | 1024x256 | `f64` | `whole` | 1.340 | 1.340 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-8T` | 4683 | EVO-X2 | 16 | 2985.9 | 8 | `control` | 1024x256 | `f64` | `panel` | 0.756 | 0.756 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-8T` | 4683 | EVO-X2 | 16 | 2985.9 | 8 | `control` | 1024x256 | `f64` | `whole` | 1.221 | 1.221 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-16T` | 4684 | EVO-X2 | 16 | 2984.5 | 16 | `control` | 1024x256 | `f64` | `panel` | 0.962 | 0.962 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `control-1024-f64-16T` | 4684 | EVO-X2 | 16 | 2984.5 | 16 | `control` | 1024x256 | `f64` | `whole` | 1.600 | 1.600 | 1.0000 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-1T` | 4685 | EVO-X2 | 16 | 2980.1 | 1 | `blocked` | 1024x256 | `f64` | `panel` | 0.610 | 0.544 | 1.1209 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-1T` | 4685 | EVO-X2 | 16 | 2980.1 | 1 | `blocked` | 1024x256 | `f64` | `whole` | 2.415 | 2.350 | 1.0278 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-4T` | 4686 | EVO-X2 | 16 | 2981.5 | 4 | `blocked` | 1024x256 | `f64` | `panel` | 0.721 | 0.573 | 1.2584 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-4T` | 4686 | EVO-X2 | 16 | 2981.5 | 4 | `blocked` | 1024x256 | `f64` | `whole` | 1.340 | 1.184 | 1.1318 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-8T` | 4687 | EVO-X2 | 16 | 2983.4 | 8 | `blocked` | 1024x256 | `f64` | `panel` | 0.756 | 0.584 | 1.2947 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-8T` | 4687 | EVO-X2 | 16 | 2983.4 | 8 | `blocked` | 1024x256 | `f64` | `whole` | 1.221 | 1.040 | 1.1733 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-16T` | 4688 | EVO-X2 | 16 | 2974.6 | 16 | `blocked` | 1024x256 | `f64` | `panel` | 0.962 | 0.746 | 1.2894 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `blocked-1024-f64-16T` | 4688 | EVO-X2 | 16 | 2974.6 | 16 | `blocked` | 1024x256 | `f64` | `whole` | 1.600 | 1.240 | 1.2902 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-1T` | 4689 | EVO-X2 | 16 | 2979.6 | 1 | `recursive` | 1024x256 | `f64` | `panel` | 0.610 | 0.553 | 1.1026 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-1T` | 4689 | EVO-X2 | 16 | 2979.6 | 1 | `recursive` | 1024x256 | `f64` | `whole` | 2.415 | 2.347 | 1.0292 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-4T` | 4690 | EVO-X2 | 16 | 2984.0 | 4 | `recursive` | 1024x256 | `f64` | `panel` | 0.721 | 0.631 | 1.1425 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-4T` | 4690 | EVO-X2 | 16 | 2984.0 | 4 | `recursive` | 1024x256 | `f64` | `whole` | 1.340 | 1.245 | 1.0760 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-8T` | 4691 | EVO-X2 | 16 | 2991.5 | 8 | `recursive` | 1024x256 | `f64` | `panel` | 0.756 | 0.647 | 1.1693 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-8T` | 4691 | EVO-X2 | 16 | 2991.5 | 8 | `recursive` | 1024x256 | `f64` | `whole` | 1.221 | 1.105 | 1.1047 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-16T` | 4692 | EVO-X2 | 16 | 2977.3 | 16 | `recursive` | 1024x256 | `f64` | `panel` | 0.962 | 0.792 | 1.2146 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `recursive-1024-f64-16T` | 4692 | EVO-X2 | 16 | 2977.3 | 16 | `recursive` | 1024x256 | `f64` | `whole` | 1.600 | 1.283 | 1.2469 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-1T` | 4693 | EVO-X2 | 16 | 2978.9 | 1 | `coarse` | 1024x256 | `f64` | `panel` | 0.610 | 0.608 | 1.0026 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-1T` | 4693 | EVO-X2 | 16 | 2978.9 | 1 | `coarse` | 1024x256 | `f64` | `whole` | 2.415 | 2.397 | 1.0079 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-4T` | 4694 | EVO-X2 | 16 | 2980.6 | 4 | `coarse` | 1024x256 | `f64` | `panel` | 0.721 | 0.704 | 1.0241 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-4T` | 4694 | EVO-X2 | 16 | 2980.6 | 4 | `coarse` | 1024x256 | `f64` | `whole` | 1.340 | 1.342 | 0.9987 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-8T` | 4695 | EVO-X2 | 16 | 2988.3 | 8 | `coarse` | 1024x256 | `f64` | `panel` | 0.756 | 0.728 | 1.0387 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-8T` | 4695 | EVO-X2 | 16 | 2988.3 | 8 | `coarse` | 1024x256 | `f64` | `whole` | 1.221 | 1.208 | 1.0105 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-16T` | 4696 | EVO-X2 | 16 | 2980.0 | 16 | `coarse` | 1024x256 | `f64` | `panel` | 0.962 | 0.912 | 1.0542 | `accepted` |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | `coarse-1024-f64-16T` | 4696 | EVO-X2 | 16 | 2980.0 | 16 | `coarse` | 1024x256 | `f64` | `whole` | 1.600 | 1.410 | 1.1348 | `accepted` |

## Cell medians (ms)

### panel

| Candidate revision | Shape | Dtype | Threads | Control | Blocked | Recursive | Coarse | Blocked ratio | Recursive ratio | Coarse ratio |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 1 | 5.798 | 4.994 | 5.070 | 5.802 | 1.1611 | 1.1436 | 0.9993 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 4 | 3.294 | 3.918 | 4.205 | 4.509 | 0.8408 | 0.7833 | 0.7305 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 8 | 3.088 | 3.720 | 4.076 | 4.545 | 0.8303 | 0.7578 | 0.6796 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 16 | 4.220 | 4.488 | 4.831 | 5.456 | 0.9404 | 0.8736 | 0.7734 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 1 | 2.697 | 2.109 | 2.148 | 2.701 | 1.2789 | 1.2554 | 0.9986 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 4 | 1.830 | 2.082 | 2.159 | 2.156 | 0.8791 | 0.8477 | 0.8490 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 8 | 1.847 | 2.064 | 2.118 | 2.195 | 0.8948 | 0.8719 | 0.8414 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 16 | 2.626 | 2.731 | 2.880 | 2.914 | 0.9615 | 0.9116 | 0.9012 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 1 | 1.325 | 1.205 | 1.227 | 1.317 | 1.1000 | 1.0806 | 1.0061 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 4 | 1.152 | 1.187 | 1.258 | 1.315 | 0.9705 | 0.9156 | 0.8759 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 8 | 1.222 | 1.196 | 1.242 | 1.341 | 1.0218 | 0.9833 | 0.9110 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 16 | 1.633 | 1.533 | 1.613 | 1.736 | 1.0648 | 1.0123 | 0.9407 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 1 | 0.610 | 0.544 | 0.553 | 0.608 | 1.1209 | 1.1026 | 1.0026 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 4 | 0.721 | 0.573 | 0.631 | 0.704 | 1.2584 | 1.1425 | 1.0241 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 8 | 0.756 | 0.584 | 0.647 | 0.728 | 1.2947 | 1.1693 | 1.0387 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 16 | 0.962 | 0.746 | 0.792 | 0.912 | 1.2894 | 1.2146 | 1.0542 |

### whole

| Candidate revision | Shape | Dtype | Threads | Control | Blocked | Recursive | Coarse | Blocked ratio | Recursive ratio | Coarse ratio |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 1 | 32.974 | 31.975 | 32.015 | 32.505 | 1.0312 | 1.0299 | 1.0144 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 4 | 10.822 | 11.443 | 11.725 | 12.068 | 0.9457 | 0.9229 | 0.8967 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 8 | 7.644 | 8.172 | 8.545 | 9.125 | 0.9353 | 0.8945 | 0.8377 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 16 | 8.692 | 8.792 | 9.172 | 9.960 | 0.9886 | 0.9477 | 0.8727 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 1 | 10.477 | 9.723 | 9.696 | 10.124 | 1.0775 | 1.0805 | 1.0348 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 4 | 4.233 | 4.497 | 4.496 | 4.527 | 0.9412 | 0.9414 | 0.9350 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 8 | 3.383 | 3.597 | 3.651 | 3.945 | 0.9406 | 0.9265 | 0.8575 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 16 | 4.109 | 4.226 | 4.506 | 4.519 | 0.9722 | 0.9120 | 0.9094 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 1 | 7.711 | 7.574 | 7.578 | 7.706 | 1.0181 | 1.0175 | 1.0007 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 4 | 3.021 | 3.043 | 3.123 | 3.197 | 0.9928 | 0.9672 | 0.9447 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 8 | 2.379 | 2.346 | 2.391 | 2.521 | 1.0143 | 0.9951 | 0.9439 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 16 | 2.720 | 2.620 | 2.709 | 2.836 | 1.0382 | 1.0040 | 0.9590 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 1 | 2.415 | 2.350 | 2.347 | 2.397 | 1.0278 | 1.0292 | 1.0079 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 4 | 1.340 | 1.184 | 1.245 | 1.342 | 1.1318 | 1.0760 | 0.9987 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 8 | 1.221 | 1.040 | 1.105 | 1.208 | 1.1733 | 1.1047 | 1.0105 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 16 | 1.600 | 1.240 | 1.283 | 1.410 | 1.2902 | 1.2469 | 1.1348 |

