# `p293.2` Householder-panel rows/region grid on evo2

- Candidate revision: `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` (`origin/prototype/143-panel-single-region`)
- Baseline revision: `5076ababa459e035bd5e35bde6c07a1ae0c6f977` (`main` at branch cut, v0.17.1; `HH143_APPROACH=control` runs the existing panel inside the candidate binary)
- Current `main`: `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`; the candidate branch does **not** contain current `main`.
- Colmat pin: `64de0de38e1df81060ea2572d83521b9cc865b87` (`colmat` 0.37.0 in `[patch.crates-io]`).

Baseline is `HH143_APPROACH=control` for the same shape, dtype, thread count, run and metric;
candidate is the named arm. `ratio = same-run control / arm` (>1 means the arm is faster).
There are two independent runs (r1 and r2) per cell; every value below is the median of 7
samples within that run, and both run values are shown (not collapsed to one median).

## Per-row medians

| Candidate revision (40-hex) | Baseline revision (40-hex) | Run | Cell | Job ID | Host | nproc --all | Measured MHz | Threads | Approach | Shape | Dtype | Metric | Baseline (ms) | Candidate (ms) | Ratio | Status |
|---|---|---:|---|---:|---|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-1T-r1` | 5663 | EVO-X2 | 16 | 2971.0 | 1 | `control` | 4096x256 | `c64` | `panel` | 5.791 | 5.791 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-1T-r1` | 5663 | EVO-X2 | 16 | 2971.0 | 1 | `control` | 4096x256 | `c64` | `whole` | 32.374 | 32.374 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-4T-r1` | 5664 | EVO-X2 | 16 | 2971.9 | 4 | `control` | 4096x256 | `c64` | `panel` | 3.319 | 3.319 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-4T-r1` | 5664 | EVO-X2 | 16 | 2971.9 | 4 | `control` | 4096x256 | `c64` | `whole` | 10.792 | 10.792 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-8T-r1` | 5665 | EVO-X2 | 16 | 2996.3 | 8 | `control` | 4096x256 | `c64` | `panel` | 3.095 | 3.095 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-8T-r1` | 5665 | EVO-X2 | 16 | 2996.3 | 8 | `control` | 4096x256 | `c64` | `whole` | 7.525 | 7.525 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-16T-r1` | 5666 | EVO-X2 | 16 | 2974.7 | 16 | `control` | 4096x256 | `c64` | `panel` | 4.266 | 4.266 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-c64-16T-r1` | 5666 | EVO-X2 | 16 | 2974.7 | 16 | `control` | 4096x256 | `c64` | `whole` | 8.481 | 8.481 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-1T-r1` | 5667 | EVO-X2 | 16 | 2972.5 | 1 | `rows` | 4096x256 | `c64` | `panel` | 5.791 | 5.800 | 0.9986 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-1T-r1` | 5667 | EVO-X2 | 16 | 2972.5 | 1 | `rows` | 4096x256 | `c64` | `whole` | 32.374 | 32.465 | 0.9972 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-4T-r1` | 5668 | EVO-X2 | 16 | 2974.1 | 4 | `rows` | 4096x256 | `c64` | `panel` | 3.319 | 1.920 | 1.7291 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-4T-r1` | 5668 | EVO-X2 | 16 | 2974.1 | 4 | `rows` | 4096x256 | `c64` | `whole` | 10.792 | 9.465 | 1.1402 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-8T-r1` | 5669 | EVO-X2 | 16 | 2988.2 | 8 | `rows` | 4096x256 | `c64` | `panel` | 3.095 | 1.230 | 2.5171 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-8T-r1` | 5669 | EVO-X2 | 16 | 2988.2 | 8 | `rows` | 4096x256 | `c64` | `whole` | 7.525 | 5.832 | 1.2903 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-16T-r1` | 5670 | EVO-X2 | 16 | 2967.8 | 16 | `rows` | 4096x256 | `c64` | `panel` | 4.266 | 1.978 | 2.1566 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-c64-16T-r1` | 5670 | EVO-X2 | 16 | 2967.8 | 16 | `rows` | 4096x256 | `c64` | `whole` | 8.481 | 6.246 | 1.3577 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-1T-r1` | 5671 | EVO-X2 | 16 | 2977.9 | 1 | `region` | 4096x256 | `c64` | `panel` | 5.791 | 5.796 | 0.9993 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-1T-r1` | 5671 | EVO-X2 | 16 | 2977.9 | 1 | `region` | 4096x256 | `c64` | `whole` | 32.374 | 32.346 | 1.0009 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-4T-r1` | 5672 | EVO-X2 | 16 | 2983.1 | 4 | `region` | 4096x256 | `c64` | `panel` | 3.319 | 2.895 | 1.1467 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-4T-r1` | 5672 | EVO-X2 | 16 | 2983.1 | 4 | `region` | 4096x256 | `c64` | `whole` | 10.792 | 10.339 | 1.0438 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-8T-r1` | 5673 | EVO-X2 | 16 | 2990.1 | 8 | `region` | 4096x256 | `c64` | `panel` | 3.095 | 2.528 | 1.2244 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-8T-r1` | 5673 | EVO-X2 | 16 | 2990.1 | 8 | `region` | 4096x256 | `c64` | `whole` | 7.525 | 6.958 | 1.0815 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-16T-r1` | 5674 | EVO-X2 | 16 | 2969.6 | 16 | `region` | 4096x256 | `c64` | `panel` | 4.266 | 2.796 | 1.5257 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-c64-16T-r1` | 5674 | EVO-X2 | 16 | 2969.6 | 16 | `region` | 4096x256 | `c64` | `whole` | 8.481 | 7.483 | 1.1332 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-1T-r1` | 5675 | EVO-X2 | 16 | 2983.1 | 1 | `control` | 4096x256 | `f64` | `panel` | 2.719 | 2.719 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-1T-r1` | 5675 | EVO-X2 | 16 | 2983.1 | 1 | `control` | 4096x256 | `f64` | `whole` | 10.223 | 10.223 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-4T-r1` | 5676 | EVO-X2 | 16 | 2987.3 | 4 | `control` | 4096x256 | `f64` | `panel` | 1.821 | 1.821 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-4T-r1` | 5676 | EVO-X2 | 16 | 2987.3 | 4 | `control` | 4096x256 | `f64` | `whole` | 4.168 | 4.168 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-8T-r1` | 5677 | EVO-X2 | 16 | 2998.3 | 8 | `control` | 4096x256 | `f64` | `panel` | 1.878 | 1.878 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-8T-r1` | 5677 | EVO-X2 | 16 | 2998.3 | 8 | `control` | 4096x256 | `f64` | `whole` | 3.403 | 3.403 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-16T-r1` | 5678 | EVO-X2 | 16 | 2983.5 | 16 | `control` | 4096x256 | `f64` | `panel` | 2.649 | 2.649 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-4096-f64-16T-r1` | 5678 | EVO-X2 | 16 | 2983.5 | 16 | `control` | 4096x256 | `f64` | `whole` | 4.142 | 4.142 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-1T-r1` | 5679 | EVO-X2 | 16 | 2977.8 | 1 | `rows` | 4096x256 | `f64` | `panel` | 2.719 | 2.717 | 1.0006 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-1T-r1` | 5679 | EVO-X2 | 16 | 2977.8 | 1 | `rows` | 4096x256 | `f64` | `whole` | 10.223 | 10.255 | 0.9969 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-4T-r1` | 5680 | EVO-X2 | 16 | 2987.1 | 4 | `rows` | 4096x256 | `f64` | `panel` | 1.821 | 0.983 | 1.8522 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-4T-r1` | 5680 | EVO-X2 | 16 | 2987.1 | 4 | `rows` | 4096x256 | `f64` | `whole` | 4.168 | 3.381 | 1.2328 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-8T-r1` | 5681 | EVO-X2 | 16 | 3001.5 | 8 | `rows` | 4096x256 | `f64` | `panel` | 1.878 | 0.763 | 2.4622 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-8T-r1` | 5681 | EVO-X2 | 16 | 3001.5 | 8 | `rows` | 4096x256 | `f64` | `whole` | 3.403 | 2.401 | 1.4177 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-16T-r1` | 5682 | EVO-X2 | 16 | 2980.1 | 16 | `rows` | 4096x256 | `f64` | `panel` | 2.649 | 1.415 | 1.8717 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-4096-f64-16T-r1` | 5682 | EVO-X2 | 16 | 2980.1 | 16 | `rows` | 4096x256 | `f64` | `whole` | 4.142 | 3.266 | 1.2681 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-1T-r1` | 5683 | EVO-X2 | 16 | 2969.3 | 1 | `region` | 4096x256 | `f64` | `panel` | 2.719 | 2.711 | 1.0031 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-1T-r1` | 5683 | EVO-X2 | 16 | 2969.3 | 1 | `region` | 4096x256 | `f64` | `whole` | 10.223 | 10.241 | 0.9983 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-4T-r1` | 5684 | EVO-X2 | 16 | 2989.8 | 4 | `region` | 4096x256 | `f64` | `panel` | 1.821 | 1.454 | 1.2523 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-4T-r1` | 5684 | EVO-X2 | 16 | 2989.8 | 4 | `region` | 4096x256 | `f64` | `whole` | 4.168 | 3.840 | 1.0855 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-8T-r1` | 5685 | EVO-X2 | 16 | 2984.4 | 8 | `region` | 4096x256 | `f64` | `panel` | 1.878 | 1.321 | 1.4211 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-8T-r1` | 5685 | EVO-X2 | 16 | 2984.4 | 8 | `region` | 4096x256 | `f64` | `whole` | 3.403 | 2.865 | 1.1878 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-16T-r1` | 5686 | EVO-X2 | 16 | 2971.2 | 16 | `region` | 4096x256 | `f64` | `panel` | 2.649 | 1.561 | 1.6969 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-4096-f64-16T-r1` | 5686 | EVO-X2 | 16 | 2971.2 | 16 | `region` | 4096x256 | `f64` | `whole` | 4.142 | 3.595 | 1.1523 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-1T-r1` | 5687 | EVO-X2 | 16 | 2984.6 | 1 | `control` | 1024x256 | `c64` | `panel` | 1.305 | 1.305 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-1T-r1` | 5687 | EVO-X2 | 16 | 2984.6 | 1 | `control` | 1024x256 | `c64` | `whole` | 7.658 | 7.658 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-4T-r1` | 5688 | EVO-X2 | 16 | 2985.6 | 4 | `control` | 1024x256 | `c64` | `panel` | 1.152 | 1.152 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-4T-r1` | 5688 | EVO-X2 | 16 | 2985.6 | 4 | `control` | 1024x256 | `c64` | `whole` | 3.015 | 3.015 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-8T-r1` | 5689 | EVO-X2 | 16 | 2992.7 | 8 | `control` | 1024x256 | `c64` | `panel` | 1.222 | 1.222 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-8T-r1` | 5689 | EVO-X2 | 16 | 2992.7 | 8 | `control` | 1024x256 | `c64` | `whole` | 2.387 | 2.387 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-16T-r1` | 5690 | EVO-X2 | 16 | 2983.3 | 16 | `control` | 1024x256 | `c64` | `panel` | 1.620 | 1.620 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-c64-16T-r1` | 5690 | EVO-X2 | 16 | 2983.3 | 16 | `control` | 1024x256 | `c64` | `whole` | 2.704 | 2.704 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-1T-r1` | 5691 | EVO-X2 | 16 | 2985.4 | 1 | `rows` | 1024x256 | `c64` | `panel` | 1.305 | 1.315 | 0.9926 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-1T-r1` | 5691 | EVO-X2 | 16 | 2985.4 | 1 | `rows` | 1024x256 | `c64` | `whole` | 7.658 | 7.664 | 0.9991 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-4T-r1` | 5692 | EVO-X2 | 16 | 2986.8 | 4 | `rows` | 1024x256 | `c64` | `panel` | 1.152 | 0.654 | 1.7621 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-4T-r1` | 5692 | EVO-X2 | 16 | 2986.8 | 4 | `rows` | 1024x256 | `c64` | `whole` | 3.015 | 2.545 | 1.1843 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-8T-r1` | 5693 | EVO-X2 | 16 | 3000.0 | 8 | `rows` | 1024x256 | `c64` | `panel` | 1.222 | 0.641 | 1.9076 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-8T-r1` | 5693 | EVO-X2 | 16 | 3000.0 | 8 | `rows` | 1024x256 | `c64` | `whole` | 2.387 | 1.832 | 1.3031 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-16T-r1` | 5694 | EVO-X2 | 16 | 2988.0 | 16 | `rows` | 1024x256 | `c64` | `panel` | 1.620 | 1.205 | 1.3445 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-c64-16T-r1` | 5694 | EVO-X2 | 16 | 2988.0 | 16 | `rows` | 1024x256 | `c64` | `whole` | 2.704 | 2.485 | 1.0882 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-1T-r1` | 5695 | EVO-X2 | 16 | 2985.1 | 1 | `region` | 1024x256 | `c64` | `panel` | 1.305 | 1.305 | 1.0001 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-1T-r1` | 5695 | EVO-X2 | 16 | 2985.1 | 1 | `region` | 1024x256 | `c64` | `whole` | 7.658 | 7.668 | 0.9987 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-4T-r1` | 5696 | EVO-X2 | 16 | 2982.0 | 4 | `region` | 1024x256 | `c64` | `panel` | 1.152 | 0.765 | 1.5052 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-4T-r1` | 5696 | EVO-X2 | 16 | 2982.0 | 4 | `region` | 1024x256 | `c64` | `whole` | 3.015 | 2.621 | 1.1502 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-8T-r1` | 5697 | EVO-X2 | 16 | 2992.4 | 8 | `region` | 1024x256 | `c64` | `panel` | 1.222 | 0.701 | 1.7425 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-8T-r1` | 5697 | EVO-X2 | 16 | 2992.4 | 8 | `region` | 1024x256 | `c64` | `whole` | 2.387 | 1.864 | 1.2805 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-16T-r1` | 5698 | EVO-X2 | 16 | 2989.0 | 16 | `region` | 1024x256 | `c64` | `panel` | 1.620 | 0.941 | 1.7217 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-c64-16T-r1` | 5698 | EVO-X2 | 16 | 2989.0 | 16 | `region` | 1024x256 | `c64` | `whole` | 2.704 | 2.243 | 1.2055 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-1T-r1` | 5699 | EVO-X2 | 16 | 2985.0 | 1 | `control` | 1024x256 | `f64` | `panel` | 0.617 | 0.617 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-1T-r1` | 5699 | EVO-X2 | 16 | 2985.0 | 1 | `control` | 1024x256 | `f64` | `whole` | 2.403 | 2.403 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-4T-r1` | 5700 | EVO-X2 | 16 | 2982.6 | 4 | `control` | 1024x256 | `f64` | `panel` | 0.728 | 0.728 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-4T-r1` | 5700 | EVO-X2 | 16 | 2982.6 | 4 | `control` | 1024x256 | `f64` | `whole` | 1.348 | 1.348 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-8T-r1` | 5701 | EVO-X2 | 16 | 2990.0 | 8 | `control` | 1024x256 | `f64` | `panel` | 0.769 | 0.769 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-8T-r1` | 5701 | EVO-X2 | 16 | 2990.0 | 8 | `control` | 1024x256 | `f64` | `whole` | 1.238 | 1.238 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-16T-r1` | 5702 | EVO-X2 | 16 | 2981.7 | 16 | `control` | 1024x256 | `f64` | `panel` | 0.962 | 0.962 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `control-1024-f64-16T-r1` | 5702 | EVO-X2 | 16 | 2981.7 | 16 | `control` | 1024x256 | `f64` | `whole` | 1.456 | 1.456 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-1T-r1` | 5703 | EVO-X2 | 16 | 2984.8 | 1 | `rows` | 1024x256 | `f64` | `panel` | 0.617 | 0.615 | 1.0020 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-1T-r1` | 5703 | EVO-X2 | 16 | 2984.8 | 1 | `rows` | 1024x256 | `f64` | `whole` | 2.403 | 2.407 | 0.9982 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-4T-r1` | 5704 | EVO-X2 | 16 | 2985.3 | 4 | `rows` | 1024x256 | `f64` | `panel` | 0.728 | 0.468 | 1.5543 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-4T-r1` | 5704 | EVO-X2 | 16 | 2985.3 | 4 | `rows` | 1024x256 | `f64` | `whole` | 1.348 | 1.100 | 1.2249 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-8T-r1` | 5705 | EVO-X2 | 16 | 2989.4 | 8 | `rows` | 1024x256 | `f64` | `panel` | 0.769 | 0.553 | 1.3909 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-8T-r1` | 5705 | EVO-X2 | 16 | 2989.4 | 8 | `rows` | 1024x256 | `f64` | `whole` | 1.238 | 1.007 | 1.2295 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-16T-r1` | 5706 | EVO-X2 | 16 | 2977.4 | 16 | `rows` | 1024x256 | `f64` | `panel` | 0.962 | 1.013 | 0.9496 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `rows-1024-f64-16T-r1` | 5706 | EVO-X2 | 16 | 2977.4 | 16 | `rows` | 1024x256 | `f64` | `whole` | 1.456 | 1.657 | 0.8789 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-1T-r1` | 5707 | EVO-X2 | 16 | 2983.7 | 1 | `region` | 1024x256 | `f64` | `panel` | 0.617 | 0.615 | 1.0029 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-1T-r1` | 5707 | EVO-X2 | 16 | 2983.7 | 1 | `region` | 1024x256 | `f64` | `whole` | 2.403 | 2.410 | 0.9970 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-4T-r1` | 5708 | EVO-X2 | 16 | 2988.1 | 4 | `region` | 1024x256 | `f64` | `panel` | 0.728 | 0.373 | 1.9502 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-4T-r1` | 5708 | EVO-X2 | 16 | 2988.1 | 4 | `region` | 1024x256 | `f64` | `whole` | 1.348 | 0.989 | 1.3632 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-8T-r1` | 5709 | EVO-X2 | 16 | 2994.4 | 8 | `region` | 1024x256 | `f64` | `panel` | 0.769 | 0.353 | 2.1801 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-8T-r1` | 5709 | EVO-X2 | 16 | 2994.4 | 8 | `region` | 1024x256 | `f64` | `whole` | 1.238 | 0.812 | 1.5248 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-16T-r1` | 5710 | EVO-X2 | 16 | 2983.5 | 16 | `region` | 1024x256 | `f64` | `panel` | 0.962 | 0.534 | 1.8029 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r1 | `region-1024-f64-16T-r1` | 5710 | EVO-X2 | 16 | 2983.5 | 16 | `region` | 1024x256 | `f64` | `whole` | 1.456 | 1.152 | 1.2643 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-1T-r2` | 5711 | EVO-X2 | 16 | 2979.9 | 1 | `control` | 4096x256 | `c64` | `panel` | 5.781 | 5.781 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-1T-r2` | 5711 | EVO-X2 | 16 | 2979.9 | 1 | `control` | 4096x256 | `c64` | `whole` | 32.293 | 32.293 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-4T-r2` | 5712 | EVO-X2 | 16 | 2972.4 | 4 | `control` | 4096x256 | `c64` | `panel` | 3.301 | 3.301 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-4T-r2` | 5712 | EVO-X2 | 16 | 2972.4 | 4 | `control` | 4096x256 | `c64` | `whole` | 10.724 | 10.724 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-8T-r2` | 5713 | EVO-X2 | 16 | 2980.3 | 8 | `control` | 4096x256 | `c64` | `panel` | 3.112 | 3.112 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-8T-r2` | 5713 | EVO-X2 | 16 | 2980.3 | 8 | `control` | 4096x256 | `c64` | `whole` | 8.118 | 8.118 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-16T-r2` | 5714 | EVO-X2 | 16 | 2967.9 | 16 | `control` | 4096x256 | `c64` | `panel` | 4.316 | 4.316 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-c64-16T-r2` | 5714 | EVO-X2 | 16 | 2967.9 | 16 | `control` | 4096x256 | `c64` | `whole` | 8.470 | 8.470 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-1T-r2` | 5715 | EVO-X2 | 16 | 2983.2 | 1 | `rows` | 4096x256 | `c64` | `panel` | 5.781 | 5.820 | 0.9932 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-1T-r2` | 5715 | EVO-X2 | 16 | 2983.2 | 1 | `rows` | 4096x256 | `c64` | `whole` | 32.293 | 32.389 | 0.9970 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-4T-r2` | 5716 | EVO-X2 | 16 | 2974.1 | 4 | `rows` | 4096x256 | `c64` | `panel` | 3.301 | 1.921 | 1.7186 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-4T-r2` | 5716 | EVO-X2 | 16 | 2974.1 | 4 | `rows` | 4096x256 | `c64` | `whole` | 10.724 | 9.526 | 1.1258 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-8T-r2` | 5717 | EVO-X2 | 16 | 2998.8 | 8 | `rows` | 4096x256 | `c64` | `panel` | 3.112 | 1.230 | 2.5297 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-8T-r2` | 5717 | EVO-X2 | 16 | 2998.8 | 8 | `rows` | 4096x256 | `c64` | `whole` | 8.118 | 6.034 | 1.3454 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-16T-r2` | 5718 | EVO-X2 | 16 | 2974.2 | 16 | `rows` | 4096x256 | `c64` | `panel` | 4.316 | 1.933 | 2.2329 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-c64-16T-r2` | 5718 | EVO-X2 | 16 | 2974.2 | 16 | `rows` | 4096x256 | `c64` | `whole` | 8.470 | 6.204 | 1.3653 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-1T-r2` | 5719 | EVO-X2 | 16 | 2981.3 | 1 | `region` | 4096x256 | `c64` | `panel` | 5.781 | 5.862 | 0.9861 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-1T-r2` | 5719 | EVO-X2 | 16 | 2981.3 | 1 | `region` | 4096x256 | `c64` | `whole` | 32.293 | 32.729 | 0.9867 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-4T-r2` | 5720 | EVO-X2 | 16 | 2980.5 | 4 | `region` | 4096x256 | `c64` | `panel` | 3.301 | 2.902 | 1.1374 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-4T-r2` | 5720 | EVO-X2 | 16 | 2980.5 | 4 | `region` | 4096x256 | `c64` | `whole` | 10.724 | 10.513 | 1.0201 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-8T-r2` | 5721 | EVO-X2 | 16 | 3001.3 | 8 | `region` | 4096x256 | `c64` | `panel` | 3.112 | 2.526 | 1.2319 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-8T-r2` | 5721 | EVO-X2 | 16 | 3001.3 | 8 | `region` | 4096x256 | `c64` | `whole` | 8.118 | 6.997 | 1.1603 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-16T-r2` | 5722 | EVO-X2 | 16 | 2953.1 | 16 | `region` | 4096x256 | `c64` | `panel` | 4.316 | 2.791 | 1.5465 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-c64-16T-r2` | 5722 | EVO-X2 | 16 | 2953.1 | 16 | `region` | 4096x256 | `c64` | `whole` | 8.470 | 7.501 | 1.1293 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-1T-r2` | 5723 | EVO-X2 | 16 | 2981.0 | 1 | `control` | 4096x256 | `f64` | `panel` | 2.717 | 2.717 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-1T-r2` | 5723 | EVO-X2 | 16 | 2981.0 | 1 | `control` | 4096x256 | `f64` | `whole` | 10.218 | 10.218 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-4T-r2` | 5724 | EVO-X2 | 16 | 2980.8 | 4 | `control` | 4096x256 | `f64` | `panel` | 1.808 | 1.808 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-4T-r2` | 5724 | EVO-X2 | 16 | 2980.8 | 4 | `control` | 4096x256 | `f64` | `whole` | 4.155 | 4.155 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-8T-r2` | 5725 | EVO-X2 | 16 | 2980.5 | 8 | `control` | 4096x256 | `f64` | `panel` | 1.868 | 1.868 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-8T-r2` | 5725 | EVO-X2 | 16 | 2980.5 | 8 | `control` | 4096x256 | `f64` | `whole` | 3.415 | 3.415 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-16T-r2` | 5726 | EVO-X2 | 16 | 2974.9 | 16 | `control` | 4096x256 | `f64` | `panel` | 2.639 | 2.639 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-4096-f64-16T-r2` | 5726 | EVO-X2 | 16 | 2974.9 | 16 | `control` | 4096x256 | `f64` | `whole` | 4.135 | 4.135 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-1T-r2` | 5727 | EVO-X2 | 16 | 2980.4 | 1 | `rows` | 4096x256 | `f64` | `panel` | 2.717 | 2.716 | 1.0005 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-1T-r2` | 5727 | EVO-X2 | 16 | 2980.4 | 1 | `rows` | 4096x256 | `f64` | `whole` | 10.218 | 10.268 | 0.9951 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-4T-r2` | 5728 | EVO-X2 | 16 | 2989.3 | 4 | `rows` | 4096x256 | `f64` | `panel` | 1.808 | 0.977 | 1.8507 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-4T-r2` | 5728 | EVO-X2 | 16 | 2989.3 | 4 | `rows` | 4096x256 | `f64` | `whole` | 4.155 | 3.369 | 1.2335 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-8T-r2` | 5729 | EVO-X2 | 16 | 2993.2 | 8 | `rows` | 4096x256 | `f64` | `panel` | 1.868 | 0.764 | 2.4448 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-8T-r2` | 5729 | EVO-X2 | 16 | 2993.2 | 8 | `rows` | 4096x256 | `f64` | `whole` | 3.415 | 2.386 | 1.4313 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-16T-r2` | 5730 | EVO-X2 | 16 | 2978.3 | 16 | `rows` | 4096x256 | `f64` | `panel` | 2.639 | 1.424 | 1.8531 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-4096-f64-16T-r2` | 5730 | EVO-X2 | 16 | 2978.3 | 16 | `rows` | 4096x256 | `f64` | `whole` | 4.135 | 3.452 | 1.1977 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-1T-r2` | 5731 | EVO-X2 | 16 | 2978.8 | 1 | `region` | 4096x256 | `f64` | `panel` | 2.717 | 2.719 | 0.9994 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-1T-r2` | 5731 | EVO-X2 | 16 | 2978.8 | 1 | `region` | 4096x256 | `f64` | `whole` | 10.218 | 10.291 | 0.9928 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-4T-r2` | 5732 | EVO-X2 | 16 | 2988.1 | 4 | `region` | 4096x256 | `f64` | `panel` | 1.808 | 1.455 | 1.2424 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-4T-r2` | 5732 | EVO-X2 | 16 | 2988.1 | 4 | `region` | 4096x256 | `f64` | `whole` | 4.155 | 3.802 | 1.0929 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-8T-r2` | 5733 | EVO-X2 | 16 | 2990.9 | 8 | `region` | 4096x256 | `f64` | `panel` | 1.868 | 1.313 | 1.4223 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-8T-r2` | 5733 | EVO-X2 | 16 | 2990.9 | 8 | `region` | 4096x256 | `f64` | `whole` | 3.415 | 2.881 | 1.1852 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-16T-r2` | 5734 | EVO-X2 | 16 | 2974.2 | 16 | `region` | 4096x256 | `f64` | `panel` | 2.639 | 1.557 | 1.6946 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-4096-f64-16T-r2` | 5734 | EVO-X2 | 16 | 2974.2 | 16 | `region` | 4096x256 | `f64` | `whole` | 4.135 | 3.603 | 1.1475 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-1T-r2` | 5735 | EVO-X2 | 16 | 2985.6 | 1 | `control` | 1024x256 | `c64` | `panel` | 1.304 | 1.304 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-1T-r2` | 5735 | EVO-X2 | 16 | 2985.6 | 1 | `control` | 1024x256 | `c64` | `whole` | 7.688 | 7.688 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-4T-r2` | 5736 | EVO-X2 | 16 | 2989.3 | 4 | `control` | 1024x256 | `c64` | `panel` | 1.162 | 1.162 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-4T-r2` | 5736 | EVO-X2 | 16 | 2989.3 | 4 | `control` | 1024x256 | `c64` | `whole` | 3.018 | 3.018 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-8T-r2` | 5737 | EVO-X2 | 16 | 2992.2 | 8 | `control` | 1024x256 | `c64` | `panel` | 1.230 | 1.230 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-8T-r2` | 5737 | EVO-X2 | 16 | 2992.2 | 8 | `control` | 1024x256 | `c64` | `whole` | 2.394 | 2.394 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-16T-r2` | 5738 | EVO-X2 | 16 | 2985.2 | 16 | `control` | 1024x256 | `c64` | `panel` | 1.617 | 1.617 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-c64-16T-r2` | 5738 | EVO-X2 | 16 | 2985.2 | 16 | `control` | 1024x256 | `c64` | `whole` | 2.707 | 2.707 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-1T-r2` | 5739 | EVO-X2 | 16 | 2984.3 | 1 | `rows` | 1024x256 | `c64` | `panel` | 1.304 | 1.312 | 0.9944 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-1T-r2` | 5739 | EVO-X2 | 16 | 2984.3 | 1 | `rows` | 1024x256 | `c64` | `whole` | 7.688 | 7.674 | 1.0018 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-4T-r2` | 5740 | EVO-X2 | 16 | 2986.6 | 4 | `rows` | 1024x256 | `c64` | `panel` | 1.162 | 0.653 | 1.7799 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-4T-r2` | 5740 | EVO-X2 | 16 | 2986.6 | 4 | `rows` | 1024x256 | `c64` | `whole` | 3.018 | 2.543 | 1.1869 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-8T-r2` | 5741 | EVO-X2 | 16 | 2992.1 | 8 | `rows` | 1024x256 | `c64` | `panel` | 1.230 | 0.634 | 1.9390 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-8T-r2` | 5741 | EVO-X2 | 16 | 2992.1 | 8 | `rows` | 1024x256 | `c64` | `whole` | 2.394 | 1.821 | 1.3147 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-16T-r2` | 5742 | EVO-X2 | 16 | 2986.5 | 16 | `rows` | 1024x256 | `c64` | `panel` | 1.617 | 1.208 | 1.3384 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-c64-16T-r2` | 5742 | EVO-X2 | 16 | 2986.5 | 16 | `rows` | 1024x256 | `c64` | `whole` | 2.707 | 2.486 | 1.0889 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-1T-r2` | 5743 | EVO-X2 | 16 | 2985.9 | 1 | `region` | 1024x256 | `c64` | `panel` | 1.304 | 1.319 | 0.9886 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-1T-r2` | 5743 | EVO-X2 | 16 | 2985.9 | 1 | `region` | 1024x256 | `c64` | `whole` | 7.688 | 7.673 | 1.0019 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-4T-r2` | 5744 | EVO-X2 | 16 | 2986.9 | 4 | `region` | 1024x256 | `c64` | `panel` | 1.162 | 0.762 | 1.5253 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-4T-r2` | 5744 | EVO-X2 | 16 | 2986.9 | 4 | `region` | 1024x256 | `c64` | `whole` | 3.018 | 2.627 | 1.1491 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-8T-r2` | 5745 | EVO-X2 | 16 | 2993.5 | 8 | `region` | 1024x256 | `c64` | `panel` | 1.230 | 0.699 | 1.7602 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-8T-r2` | 5745 | EVO-X2 | 16 | 2993.5 | 8 | `region` | 1024x256 | `c64` | `whole` | 2.394 | 1.860 | 1.2872 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-16T-r2` | 5746 | EVO-X2 | 16 | 2983.1 | 16 | `region` | 1024x256 | `c64` | `panel` | 1.617 | 0.939 | 1.7219 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-c64-16T-r2` | 5746 | EVO-X2 | 16 | 2983.1 | 16 | `region` | 1024x256 | `c64` | `whole` | 2.707 | 2.238 | 1.2093 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-1T-r2` | 5747 | EVO-X2 | 16 | 2980.5 | 1 | `control` | 1024x256 | `f64` | `panel` | 0.616 | 0.616 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-1T-r2` | 5747 | EVO-X2 | 16 | 2980.5 | 1 | `control` | 1024x256 | `f64` | `whole` | 2.401 | 2.401 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-4T-r2` | 5748 | EVO-X2 | 16 | 2986.2 | 4 | `control` | 1024x256 | `f64` | `panel` | 0.731 | 0.731 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-4T-r2` | 5748 | EVO-X2 | 16 | 2986.2 | 4 | `control` | 1024x256 | `f64` | `whole` | 1.356 | 1.356 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-8T-r2` | 5749 | EVO-X2 | 16 | 2986.8 | 8 | `control` | 1024x256 | `f64` | `panel` | 0.767 | 0.767 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-8T-r2` | 5749 | EVO-X2 | 16 | 2986.8 | 8 | `control` | 1024x256 | `f64` | `whole` | 1.238 | 1.238 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-16T-r2` | 5750 | EVO-X2 | 16 | 2982.5 | 16 | `control` | 1024x256 | `f64` | `panel` | 0.958 | 0.958 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `control-1024-f64-16T-r2` | 5750 | EVO-X2 | 16 | 2982.5 | 16 | `control` | 1024x256 | `f64` | `whole` | 1.445 | 1.445 | 1.0000 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-1T-r2` | 5751 | EVO-X2 | 16 | 2984.8 | 1 | `rows` | 1024x256 | `f64` | `panel` | 0.616 | 0.618 | 0.9978 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-1T-r2` | 5751 | EVO-X2 | 16 | 2984.8 | 1 | `rows` | 1024x256 | `f64` | `whole` | 2.401 | 2.410 | 0.9962 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-4T-r2` | 5752 | EVO-X2 | 16 | 2982.2 | 4 | `rows` | 1024x256 | `f64` | `panel` | 0.731 | 0.473 | 1.5443 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-4T-r2` | 5752 | EVO-X2 | 16 | 2982.2 | 4 | `rows` | 1024x256 | `f64` | `whole` | 1.356 | 1.101 | 1.2315 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-8T-r2` | 5753 | EVO-X2 | 16 | 2987.0 | 8 | `rows` | 1024x256 | `f64` | `panel` | 0.767 | 0.544 | 1.4094 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-8T-r2` | 5753 | EVO-X2 | 16 | 2987.0 | 8 | `rows` | 1024x256 | `f64` | `whole` | 1.238 | 0.997 | 1.2417 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-16T-r2` | 5754 | EVO-X2 | 16 | 2977.1 | 16 | `rows` | 1024x256 | `f64` | `panel` | 0.958 | 1.039 | 0.9219 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `rows-1024-f64-16T-r2` | 5754 | EVO-X2 | 16 | 2977.1 | 16 | `rows` | 1024x256 | `f64` | `whole` | 1.445 | 1.681 | 0.8597 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-1T-r2` | 5755 | EVO-X2 | 16 | 2976.2 | 1 | `region` | 1024x256 | `f64` | `panel` | 0.616 | 0.615 | 1.0014 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-1T-r2` | 5755 | EVO-X2 | 16 | 2976.2 | 1 | `region` | 1024x256 | `f64` | `whole` | 2.401 | 2.402 | 0.9994 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-4T-r2` | 5756 | EVO-X2 | 16 | 2986.6 | 4 | `region` | 1024x256 | `f64` | `panel` | 0.731 | 0.375 | 1.9498 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-4T-r2` | 5756 | EVO-X2 | 16 | 2986.6 | 4 | `region` | 1024x256 | `f64` | `whole` | 1.356 | 0.992 | 1.3670 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-8T-r2` | 5757 | EVO-X2 | 16 | 2993.9 | 8 | `region` | 1024x256 | `f64` | `panel` | 0.767 | 0.351 | 2.1828 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-8T-r2` | 5757 | EVO-X2 | 16 | 2993.9 | 8 | `region` | 1024x256 | `f64` | `whole` | 1.238 | 0.815 | 1.5191 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-16T-r2` | 5758 | EVO-X2 | 16 | 2984.4 | 16 | `region` | 1024x256 | `f64` | `panel` | 0.958 | 0.533 | 1.7978 | `accepted` |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | `5076ababa459e035bd5e35bde6c07a1ae0c6f977` | r2 | `region-1024-f64-16T-r2` | 5758 | EVO-X2 | 16 | 2984.4 | 16 | `region` | 1024x256 | `f64` | `whole` | 1.445 | 1.149 | 1.2582 | `accepted` |

## Both repeats (ms)

### panel

Each cell value is the median of 7 samples in that run; r1 and r2 are the two independent runs.

| Shape | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4096x256 | `c64` | 1 | 5.791 | 5.781 | 5.800 | 5.820 | 5.796 | 5.862 | 0.9986 | 0.9932 | 0.9993 | 0.9861 |
| 4096x256 | `c64` | 4 | 3.319 | 3.301 | 1.920 | 1.921 | 2.895 | 2.902 | 1.7291 | 1.7186 | 1.1467 | 1.1374 |
| 4096x256 | `c64` | 8 | 3.095 | 3.112 | 1.230 | 1.230 | 2.528 | 2.526 | 2.5171 | 2.5297 | 1.2244 | 1.2319 |
| 4096x256 | `c64` | 16 | 4.266 | 4.316 | 1.978 | 1.933 | 2.796 | 2.791 | 2.1566 | 2.2329 | 1.5257 | 1.5465 |
| 4096x256 | `f64` | 1 | 2.719 | 2.717 | 2.717 | 2.716 | 2.711 | 2.719 | 1.0006 | 1.0005 | 1.0031 | 0.9994 |
| 4096x256 | `f64` | 4 | 1.821 | 1.808 | 0.983 | 0.977 | 1.454 | 1.455 | 1.8522 | 1.8507 | 1.2523 | 1.2424 |
| 4096x256 | `f64` | 8 | 1.878 | 1.868 | 0.763 | 0.764 | 1.321 | 1.313 | 2.4622 | 2.4448 | 1.4211 | 1.4223 |
| 4096x256 | `f64` | 16 | 2.649 | 2.639 | 1.415 | 1.424 | 1.561 | 1.557 | 1.8717 | 1.8531 | 1.6969 | 1.6946 |
| 1024x256 | `c64` | 1 | 1.305 | 1.304 | 1.315 | 1.312 | 1.305 | 1.319 | 0.9926 | 0.9944 | 1.0001 | 0.9886 |
| 1024x256 | `c64` | 4 | 1.152 | 1.162 | 0.654 | 0.653 | 0.765 | 0.762 | 1.7621 | 1.7799 | 1.5052 | 1.5253 |
| 1024x256 | `c64` | 8 | 1.222 | 1.230 | 0.641 | 0.634 | 0.701 | 0.699 | 1.9076 | 1.9390 | 1.7425 | 1.7602 |
| 1024x256 | `c64` | 16 | 1.620 | 1.617 | 1.205 | 1.208 | 0.941 | 0.939 | 1.3445 | 1.3384 | 1.7217 | 1.7219 |
| 1024x256 | `f64` | 1 | 0.617 | 0.616 | 0.615 | 0.618 | 0.615 | 0.615 | 1.0020 | 0.9978 | 1.0029 | 1.0014 |
| 1024x256 | `f64` | 4 | 0.728 | 0.731 | 0.468 | 0.473 | 0.373 | 0.375 | 1.5543 | 1.5443 | 1.9502 | 1.9498 |
| 1024x256 | `f64` | 8 | 0.769 | 0.767 | 0.553 | 0.544 | 0.353 | 0.351 | 1.3909 | 1.4094 | 2.1801 | 2.1828 |
| 1024x256 | `f64` | 16 | 0.962 | 0.958 | 1.013 | 1.039 | 0.534 | 0.533 | 0.9496 | 0.9219 | 1.8029 | 1.7978 |

### whole

Each cell value is the median of 7 samples in that run; r1 and r2 are the two independent runs.

| Shape | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4096x256 | `c64` | 1 | 32.374 | 32.293 | 32.465 | 32.389 | 32.346 | 32.729 | 0.9972 | 0.9970 | 1.0009 | 0.9867 |
| 4096x256 | `c64` | 4 | 10.792 | 10.724 | 9.465 | 9.526 | 10.339 | 10.513 | 1.1402 | 1.1258 | 1.0438 | 1.0201 |
| 4096x256 | `c64` | 8 | 7.525 | 8.118 | 5.832 | 6.034 | 6.958 | 6.997 | 1.2903 | 1.3454 | 1.0815 | 1.1603 |
| 4096x256 | `c64` | 16 | 8.481 | 8.470 | 6.246 | 6.204 | 7.483 | 7.501 | 1.3577 | 1.3653 | 1.1332 | 1.1293 |
| 4096x256 | `f64` | 1 | 10.223 | 10.218 | 10.255 | 10.268 | 10.241 | 10.291 | 0.9969 | 0.9951 | 0.9983 | 0.9928 |
| 4096x256 | `f64` | 4 | 4.168 | 4.155 | 3.381 | 3.369 | 3.840 | 3.802 | 1.2328 | 1.2335 | 1.0855 | 1.0929 |
| 4096x256 | `f64` | 8 | 3.403 | 3.415 | 2.401 | 2.386 | 2.865 | 2.881 | 1.4177 | 1.4313 | 1.1878 | 1.1852 |
| 4096x256 | `f64` | 16 | 4.142 | 4.135 | 3.266 | 3.452 | 3.595 | 3.603 | 1.2681 | 1.1977 | 1.1523 | 1.1475 |
| 1024x256 | `c64` | 1 | 7.658 | 7.688 | 7.664 | 7.674 | 7.668 | 7.673 | 0.9991 | 1.0018 | 0.9987 | 1.0019 |
| 1024x256 | `c64` | 4 | 3.015 | 3.018 | 2.545 | 2.543 | 2.621 | 2.627 | 1.1843 | 1.1869 | 1.1502 | 1.1491 |
| 1024x256 | `c64` | 8 | 2.387 | 2.394 | 1.832 | 1.821 | 1.864 | 1.860 | 1.3031 | 1.3147 | 1.2805 | 1.2872 |
| 1024x256 | `c64` | 16 | 2.704 | 2.707 | 2.485 | 2.486 | 2.243 | 2.238 | 1.0882 | 1.0889 | 1.2055 | 1.2093 |
| 1024x256 | `f64` | 1 | 2.403 | 2.401 | 2.407 | 2.410 | 2.410 | 2.402 | 0.9982 | 0.9962 | 0.9970 | 0.9994 |
| 1024x256 | `f64` | 4 | 1.348 | 1.356 | 1.100 | 1.101 | 0.989 | 0.992 | 1.2249 | 1.2315 | 1.3632 | 1.3670 |
| 1024x256 | `f64` | 8 | 1.238 | 1.238 | 1.007 | 0.997 | 0.812 | 0.815 | 1.2295 | 1.2417 | 1.5248 | 1.5191 |
| 1024x256 | `f64` | 16 | 1.456 | 1.445 | 1.657 | 1.681 | 1.152 | 1.149 | 0.8789 | 0.8597 | 1.2643 | 1.2582 |

## Slurm job manifest

| Candidate revision | Run | Cell | Job ID | Dependency | State | Exit | Start | End | Walltime |
|---|---:|---|---:|---|---|---|---|---|---|
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-1T-r1` | 5663 | afterany:5470 | COMPLETED | 0:0 | 2026-12-27T17:02:19 | 2026-12-27T17:02:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-4T-r1` | 5664 | afterany:5663 | COMPLETED | 0:0 | 2026-12-27T17:02:21 | 2026-12-27T17:02:21 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-8T-r1` | 5665 | afterany:5664 | COMPLETED | 0:0 | 2026-12-27T17:02:24 | 2026-12-27T17:02:24 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-16T-r1` | 5666 | afterany:5665 | COMPLETED | 0:0 | 2026-12-27T17:02:27 | 2026-12-27T17:02:27 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-1T-r1` | 5667 | afterany:5666 | COMPLETED | 0:0 | 2026-12-27T17:02:30 | 2026-12-27T17:02:30 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-4T-r1` | 5668 | afterany:5667 | COMPLETED | 0:0 | 2026-12-27T17:02:33 | 2026-12-27T17:02:33 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-8T-r1` | 5669 | afterany:5668 | COMPLETED | 0:0 | 2026-12-27T17:02:36 | 2026-12-27T17:02:36 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-16T-r1` | 5670 | afterany:5669 | COMPLETED | 0:0 | 2026-12-27T17:02:39 | 2026-12-27T17:02:39 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-1T-r1` | 5671 | afterany:5670 | COMPLETED | 0:0 | 2026-12-27T17:02:40 | 2026-12-27T17:02:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-4T-r1` | 5672 | afterany:5671 | COMPLETED | 0:0 | 2026-12-27T17:02:42 | 2026-12-27T17:02:42 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-8T-r1` | 5673 | afterany:5672 | COMPLETED | 0:0 | 2026-12-27T17:02:45 | 2026-12-27T17:02:45 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-16T-r1` | 5674 | afterany:5673 | COMPLETED | 0:0 | 2026-12-27T17:02:48 | 2026-12-27T17:02:48 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-1T-r1` | 5675 | afterany:5674 | COMPLETED | 0:0 | 2026-12-27T17:02:51 | 2026-12-27T17:02:51 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-4T-r1` | 5676 | afterany:5675 | COMPLETED | 0:0 | 2026-12-27T17:02:54 | 2026-12-27T17:02:54 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-8T-r1` | 5677 | afterany:5676 | COMPLETED | 0:0 | 2026-12-27T17:02:57 | 2026-12-27T17:02:57 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-16T-r1` | 5678 | afterany:5677 | COMPLETED | 0:0 | 2026-12-27T17:03:00 | 2026-12-27T17:03:00 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-1T-r1` | 5679 | afterany:5678 | COMPLETED | 0:0 | 2026-12-27T17:03:03 | 2026-12-27T17:03:03 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-4T-r1` | 5680 | afterany:5679 | COMPLETED | 0:0 | 2026-12-27T17:03:04 | 2026-12-27T17:03:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-8T-r1` | 5681 | afterany:5680 | COMPLETED | 0:0 | 2026-12-27T17:03:07 | 2026-12-27T17:03:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-16T-r1` | 5682 | afterany:5681 | COMPLETED | 0:0 | 2026-12-27T17:03:10 | 2026-12-27T17:03:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-1T-r1` | 5683 | afterany:5682 | COMPLETED | 0:0 | 2026-12-27T17:03:10 | 2026-12-27T17:03:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-4T-r1` | 5684 | afterany:5683 | COMPLETED | 0:0 | 2026-12-27T17:03:13 | 2026-12-27T17:03:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-8T-r1` | 5685 | afterany:5684 | COMPLETED | 0:0 | 2026-12-27T17:03:16 | 2026-12-27T17:03:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-16T-r1` | 5686 | afterany:5685 | COMPLETED | 0:0 | 2026-12-27T17:03:19 | 2026-12-27T17:03:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-1T-r1` | 5687 | afterany:5686 | COMPLETED | 0:0 | 2026-12-27T17:03:22 | 2026-12-27T17:03:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-4T-r1` | 5688 | afterany:5687 | COMPLETED | 0:0 | 2026-12-27T17:03:25 | 2026-12-27T17:03:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-8T-r1` | 5689 | afterany:5688 | COMPLETED | 0:0 | 2026-12-27T17:03:28 | 2026-12-27T17:03:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-16T-r1` | 5690 | afterany:5689 | COMPLETED | 0:0 | 2026-12-27T17:03:31 | 2026-12-27T17:03:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-1T-r1` | 5691 | afterany:5690 | COMPLETED | 0:0 | 2026-12-27T17:03:34 | 2026-12-27T17:03:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-4T-r1` | 5692 | afterany:5691 | COMPLETED | 0:0 | 2026-12-27T17:03:37 | 2026-12-27T17:03:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-8T-r1` | 5693 | afterany:5692 | COMPLETED | 0:0 | 2026-12-27T17:03:40 | 2026-12-27T17:03:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-16T-r1` | 5694 | afterany:5693 | COMPLETED | 0:0 | 2026-12-27T17:03:40 | 2026-12-27T17:03:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-1T-r1` | 5695 | afterany:5694 | COMPLETED | 0:0 | 2026-12-27T17:03:43 | 2026-12-27T17:03:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-4T-r1` | 5696 | afterany:5695 | COMPLETED | 0:0 | 2026-12-27T17:03:46 | 2026-12-27T17:03:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-8T-r1` | 5697 | afterany:5696 | COMPLETED | 0:0 | 2026-12-27T17:03:49 | 2026-12-27T17:03:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-16T-r1` | 5698 | afterany:5697 | COMPLETED | 0:0 | 2026-12-27T17:03:52 | 2026-12-27T17:03:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-1T-r1` | 5699 | afterany:5698 | COMPLETED | 0:0 | 2026-12-27T17:03:55 | 2026-12-27T17:03:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-4T-r1` | 5700 | afterany:5699 | COMPLETED | 0:0 | 2026-12-27T17:03:58 | 2026-12-27T17:03:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-8T-r1` | 5701 | afterany:5700 | COMPLETED | 0:0 | 2026-12-27T17:04:01 | 2026-12-27T17:04:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-16T-r1` | 5702 | afterany:5701 | COMPLETED | 0:0 | 2026-12-27T17:04:04 | 2026-12-27T17:04:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-1T-r1` | 5703 | afterany:5702 | COMPLETED | 0:0 | 2026-12-27T17:04:07 | 2026-12-27T17:04:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-4T-r1` | 5704 | afterany:5703 | COMPLETED | 0:0 | 2026-12-27T17:04:10 | 2026-12-27T17:04:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-8T-r1` | 5705 | afterany:5704 | COMPLETED | 0:0 | 2026-12-27T17:04:10 | 2026-12-27T17:04:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-16T-r1` | 5706 | afterany:5705 | COMPLETED | 0:0 | 2026-12-27T17:04:13 | 2026-12-27T17:04:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-1T-r1` | 5707 | afterany:5706 | COMPLETED | 0:0 | 2026-12-27T17:04:16 | 2026-12-27T17:04:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-4T-r1` | 5708 | afterany:5707 | COMPLETED | 0:0 | 2026-12-27T17:04:19 | 2026-12-27T17:04:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-8T-r1` | 5709 | afterany:5708 | COMPLETED | 0:0 | 2026-12-27T17:04:22 | 2026-12-27T17:04:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-16T-r1` | 5710 | afterany:5709 | COMPLETED | 0:0 | 2026-12-27T17:04:25 | 2026-12-27T17:04:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-1T-r2` | 5711 | afterany:5710 | COMPLETED | 0:0 | 2026-12-27T17:04:28 | 2026-12-27T17:04:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-4T-r2` | 5712 | afterany:5711 | COMPLETED | 0:0 | 2026-12-27T17:04:31 | 2026-12-27T17:04:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-8T-r2` | 5713 | afterany:5712 | COMPLETED | 0:0 | 2026-12-27T17:04:34 | 2026-12-27T17:04:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-16T-r2` | 5714 | afterany:5713 | COMPLETED | 0:0 | 2026-12-27T17:04:37 | 2026-12-27T17:04:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-1T-r2` | 5715 | afterany:5714 | COMPLETED | 0:0 | 2026-12-27T17:04:40 | 2026-12-27T17:04:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-4T-r2` | 5716 | afterany:5715 | COMPLETED | 0:0 | 2026-12-27T17:04:40 | 2026-12-27T17:04:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-8T-r2` | 5717 | afterany:5716 | COMPLETED | 0:0 | 2026-12-27T17:04:43 | 2026-12-27T17:04:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-16T-r2` | 5718 | afterany:5717 | COMPLETED | 0:0 | 2026-12-27T17:04:46 | 2026-12-27T17:04:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-1T-r2` | 5719 | afterany:5718 | COMPLETED | 0:0 | 2026-12-27T17:04:49 | 2026-12-27T17:04:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-4T-r2` | 5720 | afterany:5719 | COMPLETED | 0:0 | 2026-12-27T17:04:52 | 2026-12-27T17:04:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-8T-r2` | 5721 | afterany:5720 | COMPLETED | 0:0 | 2026-12-27T17:04:55 | 2026-12-27T17:04:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-16T-r2` | 5722 | afterany:5721 | COMPLETED | 0:0 | 2026-12-27T17:04:58 | 2026-12-27T17:04:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-1T-r2` | 5723 | afterany:5722 | COMPLETED | 0:0 | 2026-12-27T17:05:01 | 2026-12-27T17:05:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-4T-r2` | 5724 | afterany:5723 | COMPLETED | 0:0 | 2026-12-27T17:05:04 | 2026-12-27T17:05:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-8T-r2` | 5725 | afterany:5724 | COMPLETED | 0:0 | 2026-12-27T17:05:07 | 2026-12-27T17:05:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-16T-r2` | 5726 | afterany:5725 | COMPLETED | 0:0 | 2026-12-27T17:05:10 | 2026-12-27T17:05:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-1T-r2` | 5727 | afterany:5726 | COMPLETED | 0:0 | 2026-12-27T17:05:10 | 2026-12-27T17:05:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-4T-r2` | 5728 | afterany:5727 | COMPLETED | 0:0 | 2026-12-27T17:05:13 | 2026-12-27T17:05:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-8T-r2` | 5729 | afterany:5728 | COMPLETED | 0:0 | 2026-12-27T17:05:16 | 2026-12-27T17:05:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-16T-r2` | 5730 | afterany:5729 | COMPLETED | 0:0 | 2026-12-27T17:05:19 | 2026-12-27T17:05:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-1T-r2` | 5731 | afterany:5730 | COMPLETED | 0:0 | 2026-12-27T17:05:22 | 2026-12-27T17:05:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-4T-r2` | 5732 | afterany:5731 | COMPLETED | 0:0 | 2026-12-27T17:05:25 | 2026-12-27T17:05:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-8T-r2` | 5733 | afterany:5732 | COMPLETED | 0:0 | 2026-12-27T17:05:28 | 2026-12-27T17:05:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-16T-r2` | 5734 | afterany:5733 | COMPLETED | 0:0 | 2026-12-27T17:05:31 | 2026-12-27T17:05:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-1T-r2` | 5735 | afterany:5734 | COMPLETED | 0:0 | 2026-12-27T17:05:34 | 2026-12-27T17:05:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-4T-r2` | 5736 | afterany:5735 | COMPLETED | 0:0 | 2026-12-27T17:05:37 | 2026-12-27T17:05:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-8T-r2` | 5737 | afterany:5736 | COMPLETED | 0:0 | 2026-12-27T17:05:40 | 2026-12-27T17:05:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-16T-r2` | 5738 | afterany:5737 | COMPLETED | 0:0 | 2026-12-27T17:05:40 | 2026-12-27T17:05:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-1T-r2` | 5739 | afterany:5738 | COMPLETED | 0:0 | 2026-12-27T17:05:43 | 2026-12-27T17:05:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-4T-r2` | 5740 | afterany:5739 | COMPLETED | 0:0 | 2026-12-27T17:05:46 | 2026-12-27T17:05:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-8T-r2` | 5741 | afterany:5740 | COMPLETED | 0:0 | 2026-12-27T17:05:49 | 2026-12-27T17:05:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-16T-r2` | 5742 | afterany:5741 | COMPLETED | 0:0 | 2026-12-27T17:05:52 | 2026-12-27T17:05:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-1T-r2` | 5743 | afterany:5742 | COMPLETED | 0:0 | 2026-12-27T17:05:55 | 2026-12-27T17:05:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-4T-r2` | 5744 | afterany:5743 | COMPLETED | 0:0 | 2026-12-27T17:05:58 | 2026-12-27T17:05:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-8T-r2` | 5745 | afterany:5744 | COMPLETED | 0:0 | 2026-12-27T17:06:01 | 2026-12-27T17:06:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-16T-r2` | 5746 | afterany:5745 | COMPLETED | 0:0 | 2026-12-27T17:06:04 | 2026-12-27T17:06:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-1T-r2` | 5747 | afterany:5746 | COMPLETED | 0:0 | 2026-12-27T17:06:07 | 2026-12-27T17:06:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-4T-r2` | 5748 | afterany:5747 | COMPLETED | 0:0 | 2026-12-27T17:06:10 | 2026-12-27T17:06:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-8T-r2` | 5749 | afterany:5748 | COMPLETED | 0:0 | 2026-12-27T17:06:10 | 2026-12-27T17:06:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-16T-r2` | 5750 | afterany:5749 | COMPLETED | 0:0 | 2026-12-27T17:06:13 | 2026-12-27T17:06:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-1T-r2` | 5751 | afterany:5750 | COMPLETED | 0:0 | 2026-12-27T17:06:16 | 2026-12-27T17:06:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-4T-r2` | 5752 | afterany:5751 | COMPLETED | 0:0 | 2026-12-27T17:06:19 | 2026-12-27T17:06:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-8T-r2` | 5753 | afterany:5752 | COMPLETED | 0:0 | 2026-12-27T17:06:22 | 2026-12-27T17:06:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-16T-r2` | 5754 | afterany:5753 | COMPLETED | 0:0 | 2026-12-27T17:06:25 | 2026-12-27T17:06:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-1T-r2` | 5755 | afterany:5754 | COMPLETED | 0:0 | 2026-12-27T17:06:28 | 2026-12-27T17:06:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-4T-r2` | 5756 | afterany:5755 | COMPLETED | 0:0 | 2026-12-27T17:06:31 | 2026-12-27T17:06:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-8T-r2` | 5757 | afterany:5756 | COMPLETED | 0:0 | 2026-12-27T17:06:34 | 2026-12-27T17:06:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-16T-r2` | 5758 | afterany:5757 | COMPLETED | 0:0 | 2026-12-27T17:06:37 | 2026-12-27T17:06:37 | 00:00:00 |

