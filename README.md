# Predictive Maintenance with LLM-Ready Pipeline

**Author:** Myriam Ammar  
**Domain:** Artificial Intelligence, Industrial Maintenance, Multi-Agent Systems  
**Dataset:** [AI4I 2020 Predictive Maintenance (Kaggle)](https://www.kaggle.com/datasets/shivamb/machine-predictive-maintenance-classification)  

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
![LLM](https://img.shields.io/badge/LLM-Prompting-purple)
![License](https://img.shields.io/badge/License-MIT-green)

##  Overview

This project proposes a complete **Predictive Maintenance Pipeline** designed to bridge the gap between raw industrial sensor data and Large Language Model (LLM) reasoning.

Based on the **AI4I 2020 Predictive Maintenance Dataset** (real-world industrial data from a production context), the system does not just classify failures but generates actionable maintenance strategies using agentic reasoning.

The project is structured around three core engineering challenges:

1.  **Problem 1:** Designing effective Prompt Engineering strategies.
2.  **Problem 2:** Building a Multi-Agent Reasoning Architecture.
3.  **Problem 3:** Ensuring Robustness via Self-Consistency.

##  Project Objectives

The main goal is to demonstrate how to integrate AI into industrial workflows reliably. Key objectives include:

*   **Data Transformation:** Converting raw telemetry (speed, torque, temperature) into an **LLM-consumable format** (textual descriptions, severity levels, operational context).
*   **Prompt Engineering:** Designing and comparing strategies (Zero-Shot, Few-Shot, Chain-of-Thought) to generate accurate maintenance recommendations.
*   **Agentic Architecture:** Developing a system of specialized agents (DataAnalyst, DomainExpert, Planner, Validator) to handle analysis and planning.
*   **Reliability:** Evaluating the stability of AI decisions through repeated runs and result aggregation (Self-Consistency).

##  Key Components

### 1. Prompt Engineering Strategies
Three approaches were implemented to optimize LLM outputs:
*   **Zero-Shot:** Direct prompting for rapid, flexible responses.
*   **Few-Shot:** Context-aware prompting using labeled examples to enforce output format.
*   **Chain-of-Thought (CoT):** A structured reasoning process breaking the problem into 6 logical steps (Validation $\to$ Root Cause $\to$ Action Plan).

### 2. Multi-Agent Reasoning Architecture
A modular system where specialized agents collaborate:
*   **DataAnalyst:** Detects anomalies based on sensor thresholds.
*   **DomainExpert:** Applies business rules to assess risk.
*   **Planner:** Prioritizes tasks and schedules maintenance windows.
*   **Validator:** Ensures consistency and quality control before output.
*   **Orchestrator:** Manages the flow and consolidates the final decision.

### 3. Self-Consistency & Robustness
To counter LLM hallucination or variability, a robustness pipeline was built:
*   **Perturbation:** Injecting slight Gaussian noise into input data.
*   **Aggregation:** Running the analysis $N$ times and aggregating results via majority voting and confidence averaging.

##  Dataset Details

The project uses the **AI4I 2020 Predictive Maintenance Dataset** from the UCI Machine Learning Repository.
*   **Nature:** Synthetic data reflecting real predictive maintenance encountered in industry.
*   **Features:** Air temperature , Process temperature , Rotational speed , Torque , Tool wear .
*   **Labels:** Includes authentic failure modes (Heat Dissipation Failure, Power Failure, Overstrain Failure, etc.).

##  Technology Stack

*   **Language:** Python
*   **Data Processing:** Pandas, NumPy
*   **Visualization:** Matplotlib, Seaborn
*   **Design & Modeling:** Mermaid (Architecture diagrams)
*   **Tools:** Jupyter Notebooks, VS Code

##  Project Structure

```text
├── data/                   # Processed dataset
├── part_a/
│   ├── problem1/           # Prompt strategies & comparisons
│   └── problem2/           # Multi-Agent logic & diagrams
├── part_b/
│   └── problem3/           # Self-consistency reports & aggregation logic
├── scripts/
│   └── maintenance_agents.py # Agent classes definition
├── reports/                # Technical reports (PDF/Markdown)
└── README.md