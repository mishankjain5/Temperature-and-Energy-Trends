rule dag:
    output:
        "workflow_dag.png"
    shell:
        """
        python workflow/scripts/generate_dag_dot.py && "C:/Users/HP/anaconda3/envs/snakemake/Library/bin/dot.exe" -Tpng dag.dot -o {output}
        """
