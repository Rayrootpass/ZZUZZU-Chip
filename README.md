# ZZUZZU Chip — Open Photonic Parallel Computing Research

**SASUNG (四星) Labs | Community research proposal | Status: concept / preliminary modeling**

ZZUZZU Chip explores whether optical interference, wavelength multiplexing, and parallel optical paths can enable useful matrix-oriented computation at competitive *system-level* energy efficiency and throughput. **One million optical paths is a long-term research target, not a demonstrated chip, tape-out, or benchmark.**

> We have not demonstrated a functional photonic processor, one million independent channels, an advantage over CPUs/GPUs, or manufacturability. Existing photonic-computing research predates this project. We welcome critical review and replication.

## Research questions
1. What constitutes an **independent optical compute path** rather than a passive routing segment?
2. How do optical power, insertion loss, phase error, crosstalk, shot noise, and detector limits scale with path count?
3. Which workloads benefit after laser, drivers, ADC/DAC, control, and cooling overheads?
4. Can hierarchical tiles, wavelength-division multiplexing (WDM), and integrated photonics scale without unacceptable calibration cost?

## Research areas
- **Optical parallel computing and interference:** define independent compute paths and evaluate how phase errors and crosstalk affect numerical accuracy.
- **Optical loss and amplification:** measure or model coupling, splitting and insertion loss; quantify amplifier noise and the electrical power it requires.
- **Cooling and thermal stability:** distinguish phase stabilization from active cooling and include their energy and calibration costs.
- **Nanophotonics and integration:** investigate waveguide routing, wavelength multiplexing, process variation and packaging constraints.

The long-term objective is to test the feasibility of **one million optical paths operating in parallel for computation**, not merely to route light through a million branches. No CPU or GPU performance advantage is claimed. Any future comparison must use the same workload and accuracy target and include wall-plug energy and full-system overhead.

## Starting point
- `simulation/power_budget.py`: reproducible **power-budget calculation**, not a Maxwell solver or processor benchmark.
- `cad/ZZUZZU_concept_layout_revA.dxf`: editable **illustrative mechanical/block layout**, in mm. Not a mask set or fabrication drawing.
- `docs/ARCHITECTURE.md`: block diagram, assumptions and known limitations.
- `docs/RESEARCH_ROADMAP.md`: falsifiable milestones and measurement criteria.
- `docs/RECRUITING.md`: open call for voluntary research contributors.
- `CONTRIBUTING.md`: how to propose, test, and review work.

## Quick start
Requires Python 3.9+ (standard library only):

```bash
python3 simulation/power_budget.py --output results/power_budget.csv
python3 -m unittest discover -s tests -v
```

The baseline uses **1 W optical input**, **10 stages × 0.2 dB insertion loss**, uniform splitting, and an **illustrative** 1 µW/path threshold. These are adjustable hypotheses, not validated device parameters. A million paths would receive approximately **0.631 µW each** in this simplified model; that alone says nothing about computational accuracy.

## Join the research
We welcome photonics researchers, optical engineers, semiconductor designers, physicists, numerical-modeling contributors, and reproducibility reviewers. See [the open call](docs/RECRUITING.md) and use [GitHub Issues](../../issues/new/choose) to propose research or express interest. **Volunteer collaboration only; no employment, salary, funding, or IP ownership is promised.**

## Responsible publication
This repository shares research questions and preliminary models, not performance or fabrication claims. The project license and contribution/IP terms are pending a separate decision; see [the license decision note](LICENSE-DECISION.md). Use Issues for non-confidential discussion. Do not submit unpublished designs, private data, or substantial contributions before applicable terms and permissions are agreed.

## Languages
[한국어 소개](docs/README_KO.md) · [Research roadmap](docs/RESEARCH_ROADMAP.md)
