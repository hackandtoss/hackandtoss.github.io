---
title: "Beyond the Prompt: Why AI Security's Future Is Written in Graphs"
date: 2026-06-18
tags: [ai-security, llms, graph-theory, research]
category: research
excerpt: "LLMs can summarize code and surface patterns, but the hardest security problems live in execution paths, dependencies, and attack chains that text alone cannot represent."
---

## Introduction

Large language models have made security work faster. They can summarize code, explain unfamiliar APIs, and help analysts move through triage more quickly. But there is a ceiling to what prompt engineering alone can do. The most dangerous vulnerabilities in modern systems are not isolated snippets of text. They emerge from relationships: how input moves across functions, how services depend on one another, and how a weakness in one layer enables compromise in another.

That is why AI security cannot stop at the prompt. If we want systems that can reason about real attack paths instead of isolated clues, we need to represent software and infrastructure the way they actually behave: as graphs.

## The Problem With Text-Only Security

Traditional LLM-based workflows flatten complex systems into linear text. That creates two major blind spots.

The first is the **linearization bottleneck**. A codebase is not a paragraph; it is a network of execution paths, conditions, and dependencies. Once that structure is flattened into plain text, critical context disappears. The model may understand what a function says, but not always how that function behaves across branches, callbacks, or indirect calls.

The second is the **neighborhood bottleneck**. Even strong models struggle when important context is distributed across many files or sits several hops away from the code currently in view. Vulnerabilities often live in those long-range connections: untrusted input enters in one place, is transformed somewhere else, and reaches a dangerous sink much later.

This is why text-only analysis often misses multi-step exploits. The issue is not just model quality. The issue is representation.

## Why Code Property Graphs Matter

If the goal is high-fidelity security analysis, we need structures that preserve how programs actually work. Code Property Graphs (CPGs) are powerful because they unify multiple views of a program into one traceable model.

- **Abstract Syntax Trees (ASTs)** capture the grammatical structure of code.
- **Control Flow Graphs (CFGs)** show how execution moves through branches, loops, and conditions.
- **Program Dependence Graphs (PDGs)** reveal how data flows across statements and functions, which is essential for taint analysis.

Together, these representations make it much easier to answer the questions that matter in security:

- Where does untrusted input enter the system?
- Which branches or transforms does it pass through?
- Can it reach a privileged operation, parser, deserializer, query, or kernel-facing component?

Tools such as Joern make this kind of graph-based indexing practical. More importantly, they create a path toward **neuro-symbolic security workflows**, where LLMs are paired with formal graph analysis instead of being asked to infer everything from text alone.

## Solving the Cross-File Context Problem

Single-file reasoning is not enough for modern applications. Real systems sprawl across services, packages, infrastructure layers, and generated code. To reason about those environments, we need inter-procedural context that survives file boundaries.

This is where an **Inter-Procedural Abstract Graph (IPAG)** becomes useful. An IPAG extends analysis beyond the local function or file and preserves the relationships between call sites, data dependencies, and downstream effects. Instead of asking an LLM to reconstruct those links from scattered text, we can hand it structured evidence about how the system connects.

That changes the role of the model. Rather than guessing the full attack path, the LLM can interpret, explain, prioritize, and investigate paths that have already been grounded in graph-based analysis.

## Turning CVE Text Into Attack Graphs

Code is only one side of the problem. Vulnerability intelligence is also messy. CVE writeups, advisories, and incident reports are usually written in natural language, which makes large-scale chaining difficult.

Systems such as GRAPHENE point to a better approach. By applying named entity recognition to vulnerability descriptions, they extract machine-readable elements such as:

1. Vulnerability type
2. Affected product
3. Root cause
4. Impact
5. Attacker type
6. Attack vector

Once those elements are structured, they can be treated as graph components. The postcondition of one vulnerability can become the precondition of another. That is how isolated disclosures become attack paths.

This matters because defenders rarely lose to one bug in isolation. They lose to chains: an exposed service enables code execution, code execution enables credential theft, credential theft enables lateral movement, and lateral movement enables data loss or infrastructure takeover. Graphs model those chains naturally. Text does not.

## Why Benchmark Comfort Is Misleading

Graph machine learning has often looked stronger on paper than it does in the wild. Many classic benchmarks are too small, too clean, or too saturated to reflect real security environments. Random train-test splits can also create an overly optimistic picture of generalization.

That is why the Open Graph Benchmark (OGB) matters. It pushes evaluation toward scale, diversity, and out-of-distribution performance. In security, that distinction is critical. A model that performs well on familiar graph patterns but fails on unfamiliar topologies will not help much against new exploit chains or zero-day behavior.

The real question is not whether a model can classify nodes in a tidy academic dataset. The real question is whether it can help analysts reason about noisy, evolving, enterprise-scale systems with millions of relationships and incomplete information.

## The Cross-Layer Domino Effect

One of the most important ideas in graph-based security is that vulnerabilities do not stay confined to a single layer. A flaw in an application library can become a pathway into the operating system. A cryptographic weakness can unlock access that makes a hardware or kernel-level issue exploitable.

That is the value of **cumulative, multi-layer attack graphs**. They show not only what can happen inside one domain, but how an attacker can jump from one layer to another. In practice, that means connecting application logic, machine learning components, system services, network topology, and hardware assumptions into one model of risk.

Seen this way, security posture is less like a checklist and more like a domino map. The question is not "Is this component vulnerable?" The better question is "What becomes reachable if this component falls?"

## Defense Becomes an Optimization Problem

Once attack paths are represented as graphs, defense becomes more strategic. Instead of patching blindly, teams can prioritize the changes that break the most dangerous chains.

One useful approach is to score edges by both exploitability and impact:

1. **Edge Exploitability Score (EES):** how realistically a path can be traversed
2. **Edge Impact Score (EIS):** how much damage becomes reachable downstream
3. **Edge Risk Score (ERS):** a combined measure for prioritization

From there, graph algorithms such as **vertex cover** become operationally meaningful. Rather than asking which single issue looks scariest in isolation, we can ask which smallest set of remediations interrupts the greatest number of critical attack paths.

That is a much better fit for real security teams, who always operate under constraints. Time, staffing, and patch windows are finite. Graph-informed prioritization helps spend those resources where they actually reduce systemic risk.

## From Reactive to Predictive Security

The broader shift here is from reactive security to predictive security. Checklists, prompts, and one-off scans still have value, but they are not enough for systems defined by scale and interdependence. The more complex our environments become, the more security has to be grounded in structure.

LLMs will remain useful, but their best role is not to replace formal analysis. It is to work alongside it: summarizing findings, explaining attack paths, assisting analysts, and accelerating investigation on top of graph-based evidence.

If modern software is a topology of code, infrastructure, and trust boundaries, then our security tooling has to see that topology too. The future of AI security will not be written in prompts alone. It will be written in graphs.

## Selected References

This post was informed by a broader research set. The references below are the highest-confidence sources directly reflected in the argument and terminology used here.

- Fabian Yamaguchi, Nico Golde, Daniel Arp, and Konrad Rieck. [*Modeling and Discovering Vulnerabilities with Code Property Graphs*](https://fabianyamaguchi.com/files/2014-ieeesp.pdf). IEEE Symposium on Security and Privacy, 2014.
- Joern Documentation. [*Code Property Graph*](https://docs.joern.io/code-property-graph/).
- Xin Jin, Charalampos Katsis, Fan Sang, Jiahao Sun, Elisa Bertino, Ramana Rao Kompella, and Ashish Kundu. [*Graphene: Infrastructure Security Posture Analysis with AI-generated Attack Graphs*](https://arxiv.org/abs/2312.13119), 2023.
- Weihua Hu, Matthias Fey, Marinka Zitnik, Yuxiao Dong, Hongyu Ren, Bowen Liu, Michele Catasta, and Jure Leskovec. [*Open Graph Benchmark: Datasets for Machine Learning on Graphs*](https://arxiv.org/abs/2005.00687), 2020.
- Weihua Hu, Matthias Fey, Hongyu Ren, Maho Nakata, Yuxiao Dong, and Jure Leskovec. [*OGB-LSC: A Large-Scale Challenge for Machine Learning on Graphs*](https://arxiv.org/abs/2103.09430), 2021.
- Yaqin Zhou, Shangqing Liu, Jingkai Siow, Xiaoning Du, and Yang Liu. *Devign: Effective Vulnerability Identification by Learning Comprehensive Program Semantics via Graph Neural Networks*. NeurIPS, 2019.
- Giorgos Bouritsas, Fabrizio Frasca, Stefanos Zafeiriou, and Michael M. Bronstein. [*Improving Graph Neural Network Expressivity via Subgraph Isomorphism Counting*](https://arxiv.org/abs/2006.09252), 2020.
- Yue Yu, Han Gao, Xintao Wu, Zhenchang Xing, Lin Chen, and Geguang Pu. [*Vulnerability Detection with Graph Simplification and Enhanced Graph Representation Learning*](https://arxiv.org/abs/2302.04675), 2023.
- Yu Luo, Weifeng Xu, and Dianxiang Xu. [*Detecting Code Vulnerabilities with Heterogeneous GNN Training*](https://arxiv.org/abs/2502.16835), 2025.
- Miles Farmer, Ekincan Ufuktepe, Anne Watson, Hialo Muniz Carvalho, Vadim Okun, Zineb Maasaoui, and Kannappan Palaniappan. [*Software Vulnerability Detection Using a Lightweight Graph Neural Network*](https://arxiv.org/abs/2603.29216), 2026.
