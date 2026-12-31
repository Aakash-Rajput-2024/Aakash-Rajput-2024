<p align="center">
  <a href="https://portfolio.aakashrajput2004.workers.dev/"><img src="assets/title.gif" width="848" alt="Aakash Rajput. Pixel-art title screen with a turning Earth and a satellite."></a>
</p>

<p align="center">
  <a href="https://portfolio.aakashrajput2004.workers.dev/#/quick"><img src="assets/quick-view.png" width="250" alt="Quick view: one page, 30 seconds"></a>
  <a href="https://portfolio.aakashrajput2004.workers.dev/#/explore"><img src="assets/explore.png" width="250" alt="Explore: visit the lab and house"></a>
  <a href="mailto:aakashrajput2004@gmail.com"><img src="assets/email.png" width="250" alt="Email: say hello"></a>
</p>

I write GPU kernels and do ML research. Undergrad at IIT Patna.

<h2><a href="https://github.com/search?q=author%3AAakash-Rajput-2024+type%3Apr&type=pullrequests"><img src="assets/quest-log.png" width="164" alt="Quest log"></a></h2>

My open-source pull requests. Cleared means merged, active means in review.

| Status | Project | Quest |
| :-- | :-- | :-- |
| <a href="https://github.com/vllm-project/vllm-metal/pull/1769"><img src="assets/cleared.png" width="94" align="center" alt="Cleared"></a> | [vllm-metal #1769](https://github.com/vllm-project/vllm-metal/pull/1769) | Correct the docs for image, speech and video embeddings |
| <a href="https://github.com/vllm-project/vllm-metal/pull/1692"><img src="assets/cleared.png" width="94" align="center" alt="Cleared"></a> | [vllm-metal #1692](https://github.com/vllm-project/vllm-metal/pull/1692) | Faster decoding for image and video requests on Apple Silicon |
| <a href="https://github.com/alpaka-group/alpaka/pull/2803"><img src="assets/active.png" width="82" align="center" alt="Active"></a> | [alpaka #2803](https://github.com/alpaka-group/alpaka/pull/2803) | Run the full test suite on macOS in CI |
| <a href="https://github.com/root-project/root/pull/24867"><img src="assets/active.png" width="82" align="center" alt="Active"></a> | [ROOT #24867](https://github.com/root-project/root/pull/24867) | Report CUDA kernel launches that fail, instead of returning 0.0 |
| <a href="https://github.com/alpaka-group/alpaka/pull/2800"><img src="assets/active.png" width="82" align="center" alt="Active"></a> | [alpaka #2800](https://github.com/alpaka-group/alpaka/pull/2800) | Show the correct CPU name on Apple Silicon |
| <a href="https://github.com/vllm-project/vllm-metal/pull/1739"><img src="assets/active.png" width="82" align="center" alt="Active"></a> | [vllm-metal #1739](https://github.com/vllm-project/vllm-metal/pull/1739) | Correct scores for rerankers converted from language models |
| <a href="https://github.com/arrayfire/arrayfire/pull/3786"><img src="assets/active.png" width="82" align="center" alt="Active"></a> | [ArrayFire #3786](https://github.com/arrayfire/arrayfire/pull/3786) | Remove a data race from the CUDA homography kernels |
| <a href="https://github.com/ML4EP/sofieBLAS/pull/23"><img src="assets/active.png" width="82" align="center" alt="Active"></a> | [sofieBLAS #23](https://github.com/ML4EP/sofieBLAS/pull/23) | Let matrix multiplies write into a block of a larger buffer |
| <a href="https://github.com/ML4EP/sofieBLAS/pull/17"><img src="assets/active.png" width="82" align="center" alt="Active"></a> | [sofieBLAS #17](https://github.com/ML4EP/sofieBLAS/pull/17) | Stop the CPU matrix multiply from reading past the bias vector |

<h2><a href="https://portfolio.aakashrajput2004.workers.dev/#/quick"><img src="assets/working-on.png" width="180" alt="Working on"></a></h2>

**Quark–gluon plasma classifier**, FIAS Frankfurt. A 3D-CNN and Transformer that sorts simulated heavy-ion collisions. It reaches 96.70% test accuracy, and the CNN baseline reaches 95.38%.

**[Speculative decoding from scratch](https://github.com/Aakash-Rajput-2024/spec-decoding-from-scratch)**. One engine with five attention versions to compare: PyTorch, Triton, CUDA, cuBLAS and CuTe.

<h2><a href="https://portfolio.aakashrajput2004.workers.dev/#/quick"><img src="assets/past-projects.png" width="228" alt="Past projects"></a></h2>

**Thermal drone geo-localisation**, Inter IIT Tech Meet 15.0 <a href="https://portfolio.aakashrajput2004.workers.dev/#/quick"><img src="assets/silver-medal.png" width="154" align="center" alt="Silver Medal"></a><br>
Finds where a drone is from one thermal photo and a satellite map, on a Jetson Orin NX. I was a lead on the IIT Patna team, and we won silver in the ideaForge problem statement.

**HASTE**, IIT Patna. Sparse attention for long-context LLM inference. I wrote the CUDA C++ decode kernels and ran the baseline benchmarks. Paper under review.

**[FlashAttention from scratch](https://github.com/Aakash-Rajput-2024/flash-attention-cuda)**. A tiled CUDA kernel that never stores the full N × N score matrix, with a CPU reference to check it.
