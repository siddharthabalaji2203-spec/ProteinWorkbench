# ProteinWorkbench

**An independent computational protein science and structural bioinformatics workspace.**

ProteinWorkbench is a hands-on research and learning project focused on understanding proteins through computational methods. It brings together sequence analysis, structural bioinformatics, molecular visualization, and molecular simulation in a reproducible Python-based environment.

The project emphasizes practical implementation, scientific reasoning, reproducibility, and transparent documentation.

## Objectives

- Explore protein sequences and their physicochemical properties.
- Analyse and visualize three-dimensional protein structures.
- Investigate secondary structure and structural similarity.
- Learn structural preparation, validation, and repair workflows.
- Develop foundations in molecular simulation.
- Build reproducible computational biology tools and workflows.

## Project Structure

```text
ProteinWorkbench/
├── configs/                # Environment and workflow configurations
├── data/
│   ├── raw/                # Original, unmodified input data
│   ├── processed/          # Cleaned and transformed data
│   └── reference/          # Reference structures and annotations
├── docs/                   # Documentation and workstation records
├── figures/                # Generated visualizations
├── logs/                   # Execution logs
├── notebooks/              # Exploratory analysis
├── results/
│   ├── sequence/
│   ├── structure/
│   └── simulation/
└── scripts/
    ├── sequence/
    ├── structure/
    └── simulation/
```


## Computational Toolchain

| Area | Tools |
|---|---|
| Scientific computing | NumPy, SciPy, pandas |
| Sequence analysis | Biopython |
| Structural bioinformatics | Biotite, Gemmi, DSSP |
| Structure visualization | PyMOL, py3Dmol |
| Structural comparison | TM-align, Foldseek |
| Structure preparation | PDBFixer |
| Molecular simulation | OpenMM, MDTraj |
| Machine learning | scikit-learn, PyTorch |
| Development | Python, JupyterLab, Git |

## Current Development Status

**Stage: Initial ubiquitin structural-biology benchmark completed.**

The computational environment has been configured and documented, including GPU-enabled PyTorch and OpenMM.

The initial benchmark uses ubiquitin (PDB ID: 1UBQ; chain A) as a test system.

Completed analyses include:
- Protein sequence extraction and amino-acid composition.
- Physicochemical characterization.
- Secondary-structure assignment using DSSP.
- Residue-level relative solvent accessibility analysis.
- Molecular visualization and accessibility mapping using PyMOL.
- Export of residue-level structural features to CSV.
- Analytical visualization of accessibility and secondary-structure composition.

Structural comparison and molecular simulation remain planned stages.

Results are preliminary computational characterizations of the selected structure, not experimental findings.


## Planned Roadmap

- [ ] Establish a reproducible protein sequence analysis workflow.
- [ ] Perform sequence characterization of ubiquitin.
- [ ] Visualize and inspect the 1UBQ structure.
- [ ] Calculate secondary-structure assignments using DSSP.
- [ ] Assess structural integrity using PDBFixer.
- [ ] Explore structural comparison using TM-align and Foldseek.
- [ ] Develop introductory molecular simulation workflows.
- [ ] Document findings and computational limitations.

## Reproducibility Principles

1. Preserve original input data.
2. Separate raw, processed, and generated data.
3. Record software versions and computational parameters.
4. Keep analysis scripts reusable and documented.
5. Avoid unsupported biological conclusions.
6. Make workflows reproducible wherever possible.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

Third-party software, datasets, and structural resources remain subject to their respective licenses and usage conditions.

---

*An independent learning and research-development project in computational protein science.*
