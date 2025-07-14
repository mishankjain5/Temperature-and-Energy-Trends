# Project Requirements

## Functional Requirements

This section outlines the data analysis workflow for the project Temperature & Energy Consumption in Germany, describing how household electricity consumption responds to monthly temperature variations.

### Abstract Workflow (UML Activity Diagram)

The diagram below summarizes the end-to-end data analysis process in terms of core functional steps, using UML activity diagram notation.

![Activity Diagram](UML_Diagram.drawio.png)

### Workflow Implementation Details

This table maps each operation node from the workflow diagram to its inputs, outputs, and implementation used for analyzing the relationship between climate and energy consumption.

![Workflow Implementation](Workflow_Table.png)

## Non-Functional Requirements

These are additional project requirements that go beyond the functional workflow:

- *Reproducibility*: The entire analysis pipeline will be implemented using Snakemake, with each processing step defined as a rule. Each rule will execute dedicated, modular Python scripts as components. The workflow will be fully reproducible on any system with the required dependencies
- *Data Integrity*: Raw data files will be stored in a designated /data/raw/ directory. All data transformation steps will occur in downstream rules and output to separate directories such as /data/processed/. Transformations will be implemented in Python scripts, and clearly logged via logging features.
- *Documentation*: Each Snakemake rule and Python script must be accompanied by descriptive comments. Additionally, a comprehensive README and relevant markdown documentation should be included under /docs/, explaining the overall workflow, logic behind each rule, assumptions, and expected outcomes.
- *Performance*: The workflow should be designed for efficient execution on standard hardware (≤8 GB RAM) by minimizing memory usage and leveraging Snakemake's ability to parallelize tasks where applicable. 
- *Usability*: All code should follow clean coding principles with consistent naming conventions and clear modular structure. (/data, /scripts, /docs, /workflow).
- *Version Control*: The repository must be managed with Git, with atomic and meaningful commit messages that reflect changes in the workflow. .gitignore should exclude all generated and intermediate files (e.g., .log, .venv).