# Diagramme Architecture - Problem 2

```mermaid
flowchart TD
    A[Input: Equipment Data] --> B[DataAnalystAgent]
    B --> C[DomainExpertAgent]
    C --> D[PlannerAgent]
    B --> D
    D --> E[ValidatorAgent]
    E --> F[Final Decision]

    subgraph Agents
    B
    C
    D
    E
    end

    style A fill:#f9f,stroke:#333,stroke-width:1px
    style F fill:#9f9,stroke:#333,stroke-width:1px
```
