<p align="center"><img src="assets/hero-name.svg" alt="Tanush Pavan" width="100%" /></p>

<p align="center">
  <a href="https://github.com/HUNT-001"><img src="assets/github-button.svg" alt="GitHub" height="46" /></a>&nbsp;
  <a href="https://www.linkedin.com/in/vakkalagadda-tanush-pavan-a37a20308/"><img src="assets/linkedin-button.svg" alt="LinkedIn" height="46" /></a>&nbsp;
  <a href="https://tanushpavan.vercel.app/"><img src="assets/portfolio-button.svg" alt="Portfolio" height="46" /></a>&nbsp;
  <a href="mailto:tanushpavanv@gmail.com"><img src="assets/email-button.svg" alt="Email" height="46" /></a>
</p>

<p align="center"><b>I design and verify hardware, and make ML run efficiently on it.</b></p>

<p align="center"><img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=17&pause=1600&color=93C5FD&center=true&vCenter=true&width=980&lines=RTL+design+%26+verification;SystemVerilog+%C2%B7+RISC-V+%C2%B7+FPGA+%2F+HLS;Quantization+%C2%B7+inference+%C2%B7+edge+AI+on+real+hardware;Open+to+Summer+2027+internships" alt="RTL design and verification; SystemVerilog, RISC-V, FPGA/HLS; quantization, inference, edge AI on real hardware; open to Summer 2027 internships" /></p>

<p align="center"><img src="assets/terminal-boot.svg" alt="Boot Sequence" width="100%" /></p>

<p align="center">
B.Tech EEE at Amrita Vishwa Vidyapeetham, Coimbatore (2024–2028), with a concurrent BS in Data Science at IIT Madras.<br>
Two tracks: <b>RTL design &amp; verification</b> (SystemVerilog, RISC-V, FPGA/HLS, AI-assisted verification) and <b>ML systems</b> (inference optimization, quantization, edge/onboard AI on real hardware).<br>
<b>Open to Summer 2027 internships (1 Apr – 30 Jun 2027):</b> RTL design, design verification, FPGA, ML systems / inference.
</p>

<img src="assets/divider-waveform.svg" alt="" width="100%" />

<p align="center"><img src="assets/codesign-loop.svg" alt="Co-design loop: network, quantization, mapping, RTL, measurement, and back to the model" width="100%" /></p>

<p align="center">
To build hardware for ML, I need to understand how the models behave on it. My projects follow this loop: pick a network, choose its numerics, map it onto a target, build and verify the RTL, measure, then change whichever side is the bottleneck.<br>
<sub>Hardware is where I'm deepest; I'm building up the model side (training, quantization methods, runtimes) alongside it.</sub>
</p>

<img src="assets/banner-experience.svg" alt="Experience" width="100%" />

| | |
|:--|:--|
| **Edge AI / FPGA Intern, ADRIN (ISRO)**<br>14 May – 29 Jun 2026 | Worked on onboard AI and FPGA systems for Earth Observation satellites. Deployed an INT8 MobileViTv2-XS vision transformer on AMD Versal VCK190 (Vitis AI / HLS / Vivado) at sub-100 ms, and mapped latency, throughput and utilization trade-offs across Versal and Zynq. |
| **AI-ML Engineering Intern, AcmeGrade**<br>May – Jul 2025 | Built a production spam/ham classifier (TF-IDF → Random Forest with a logistic-regression meta-model) for high-volume enterprise streams, then re-architected real-time inference with batching and vectorized preprocessing, cutting processing latency 13.4%. |

<img src="assets/banner-projects.svg" alt="Projects" width="100%" />

### Hardware: RTL, verification, FPGA

**[Agentic RISC-V Verification Platform](https://github.com/HUNT-001/ai-chip-design-platform)** (AVA · VOE)
When an automated agent reports a design as verified, why believe it? I built a 12-agent pipeline that takes RTL to a testbench, diffs the design's commit log against a golden ISS instruction by instruction, analyses coverage and writes new tests for what hasn't been reached. Most agents run with no EDA toolchain. VOE is a frozen kernel where a claim can't exist without a re-checkable witness.
**Result:** 1,153 passing tests and a 10-board corpus (including cv32e40p FIFO and Ibex ALU), all reproducible with `./run_tests.sh`. `RISC-V` `Verilator` `Spike` `SymbiYosys` `Python`

**[BNN Systolic Accelerator](https://github.com/HUNT-001/BNN-Accelerator)** (patent-pending)
Edge inference needs far more operations per watt than a conventional MAC array gives. I designed and verified a 64×64 systolic-array binary neural network accelerator in SystemVerilog, with full RTL verification and performance analysis.
**Result:** 374.5 GOP/s, 92.8 GOP/s/W, 10.67× speedup, 79.29% CIFAR-10 accuracy. `SystemVerilog` `systolic array` `BNN`

### ML systems: inference, quantization, edge

**[MobileViTv2-XS on AMD Versal VCK190](blogs/case-studies/mobilevit-on-versal.md)**
A vision transformer had to run onboard for Earth-observation inference. I quantized it to INT8 and deployed it with Vitis AI, HLS and Vivado, working on the memory-hierarchy side, where attention is the bandwidth problem.
**Result:** sub-100 ms inference. `INT8` `Versal` `HLS` `ViT`

**[Anvil: hardware-aware LLM quantization agent](https://github.com/HUNT-001/adaptive-llm-quantization)** (Arm AI Optimization Challenge)
Choosing per-layer quantization configs across 2.7×10⁸ options is too slow to brute-force. I built a surrogate-guided search agent for on-device LLMs.
**Result:** matched a greedy search's 60-evaluation result in ~9 on-device evals, with 1.8× faster time-to-first-token. `llama.cpp` `KleidiAI` `quantization`

<img src="assets/banner-achievements.svg" alt="Recognition" width="100%" />

| Competition | Result |
|:--|:--|
| IEEE GRSS · SAADRI: GeoReach (Sentinel-1 SAR flood mapping) | Winner |
| MunichTech EXPO 2026: DriftSense (SEM-image localization) | Winner |
| AI Infra Summit Hackathon (lablab.ai) | Runner-up (2nd) |
| SPARK 3.0 IEEE EO Hackathon (SAR flood mapping) | Super Six finalist |
| Smart India Hackathon 2025 | Grand Finale, national finalist |
| Analog Circuit Design Challenge (IIT Madras) · Mirabilis Design Hacks | Finalist |

<img src="assets/banner-tech-stack.svg" alt="Stack" width="100%" />

<p align="center">
  <img src="assets/tile-systemverilog.svg" height="50" /> <img src="assets/tile-uvm.svg" height="50" /> <img src="assets/tile-cocotb.svg" height="50" /> <img src="assets/tile-vivado.svg" height="50" /> <img src="assets/tile-embedded-c.svg" height="50" />
</p>

**HDL / verification:** SystemVerilog, Verilog, UVM, cocotb, Verilator · **FPGA:** Vitis HLS, Vivado, Versal · **Systems / ML:** C++, Python, PyTorch, INT8/GGUF quantization

<img src="assets/banner-github-stats.svg" alt="Activity" width="100%" />

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/snake-ocean.svg">
    <img alt="Contribution snake animation" src="assets/snake.svg" width="100%" />
  </picture>
</p>

<p align="center"><img src="./profile-3d-contrib/profile-night-view.svg" alt="3D contribution graph" width="100%" /></p>

<img src="assets/banner-connect.svg" alt="Contact" width="100%" />

<p align="center">
<a href="mailto:tanushpavanv@gmail.com">tanushpavanv@gmail.com</a> · <a href="https://www.linkedin.com/in/vakkalagadda-tanush-pavan-a37a20308/">LinkedIn</a> · <a href="https://tanushpavan.vercel.app/">Portfolio</a><br>
Available for Summer 2027 internships, 1 Apr – 30 Jun 2027.<br>
<sub>This repo also runs a <a href="dreams/log.json">nightly generated log</a> from my commit activity; the earlier long-form profile is kept in <a href="README-full.md">README-full.md</a>.</sub>
</p>
