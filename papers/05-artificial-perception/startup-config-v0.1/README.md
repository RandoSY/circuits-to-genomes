# Operational control markers: real startup configuration calibration v0.1

Companion to Paper 05 — Artificial Perception · 5 December 2026

## Purpose
Test whether an observational instrument can learn recurrent structural roles from authentic computer initialization/configuration documents. Biological motivation: initiation markers, context, ordering, and relationships between controls—not simply nucleotide composition. A known-answer computer benchmark calibrates structural recognition, not biological causal equivalence.

## Inputs
16 nonrandom upstream systemd service unit files/templates pinned to commit b1bc1f301ed7ed220666d658293e131e17f9f03c. Twelve selected initialization-related units form discovery; four other system services form holdout. The selection and split are investigator/AI chosen. Several are templates or include build-time conditionals; no effective installed units or live boot traces are reconstructed. Source files are linked rather than redistributed.

## Method
Read comments-free key=value directives grouped by bracketed section. Join backslash continuations. This lightweight parser is not a complete systemd interpreter. Fit a per-key majority section on discovery units only, abstaining for unknown keys or tied votes. Compare held-out section assignments to the parsed section headers and to the most common discovery section on the same covered observations. Shuffle held-out section labels within each unit 500 times as a descriptive control; shared conventions and dependent lines invalidate a claim of independent statistical samples. No commands in the source files are run. Source labels are used during discovery; this is a structural generalization benchmark, not an unsupervised discovery of causal semantics.

## Results
- Discovery: 12 units, 165 directives, 32 distinct keys.
- Holdout: 4 units, 161 directives; 41 covered and 120 abstentions.
- Covered directives assigned to correct sections: 41/41; most-common-section baseline: 31/41.
- Within-unit shuffled section labels: mean 13.07 correct; maximum 21; 0/500 at least observed.
- Counts by documented directive type across the 16 units are in results.json. These counts are not independent samples or a causal graph.

This establishes that known syntax/section membership can generalize to some unseen unit files, not that a machine has inferred execution dependencies or invented a concept. Shared systemd grammar is deliberately planted by software authors.

## Structural distinctions for the research program
Systemd documents separate ordering (After/Before), requirement/dependency (Requires/Wants), conditional eligibility (Condition*), execution (ExecStart), and lifecycle semantics (Type/RemainAfterExit). File order is not boot order; declared ordering is not a requirement, and dependency graphs do not prove causal mechanisms. Transfer the distinctions as questions, not labels imposed on biology: identity of a marker, relative location, activation context, association with outcomes, redundancy, and ordering constraints.

## Natural transcription reference arm — prospective
RegulonDB v12 catalogs 16 high-throughput transcription-start datasets and 5 termination datasets (https://pmc.ncbi.nlm.nih.gov/articles/PMC10767902/). Thomason et al. experimentally mapped E. coli start sites using differential RNA-seq (https://pubmed.ncbi.nlm.nih.gov/25266388/); the NIH provides associated genome-browser data (https://www.nichd.nih.gov/research/atNICHD/Investigators/storz/data-protocols/browsers). GSE144621 provides independent reporter-assay measurements of thousands of reported start sites; its authors distinguish detected starts from productive transcription (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE144621). These sources are identified, not downloaded or analyzed in this calibration.

For a prospective observational comparison, freeze genome build, coordinate conventions, strand, assay conditions, and locus partitions; measure positional and relational distributions around observed starts, compare matched control regions, and validate candidate associations independently. No promoter optimization, synthetic design or activity prediction is part of this release. Different measurements must remain in their native units and contexts; comparison to startup data is methodological, not evidence that cells use software.

## Reproduction
Node.js 18+; download the pinned sources using fetch-inputs.cjs, then run `node reproduce.cjs inputs > reproduced.json`. The original observations were fetched through GitHub and computed with JavaScript; the standalone wrapper is provided for local reproduction. The analysis uses SHA-1 Git blob IDs as provenance; downloader verifies hashes. Sources are upstream systemd, LGPL-2.1-or-later. See https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html and https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html for semantics.

Human investigator proposed the cross-domain initialization comparison. AI assisted data selection, analysis, code and documentation. Independent review, actual boot traces and natural TSS analysis remain pending.
