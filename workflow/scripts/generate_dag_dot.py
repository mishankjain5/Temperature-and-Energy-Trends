import subprocess

with open("dag.dot", "w", encoding="utf-8") as f:
    subprocess.run(
        ["snakemake", "--dag", "--configfile", "config/config.yaml"],
        stdout=f,
        check=True
    )
