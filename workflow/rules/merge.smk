rule merge_data:
    input:
        climate=config["paths"]["processed_climate"],
        energy=config["paths"]["processed_energy"]
    output:
        config["paths"]["merged_data"]
    conda:
        "../envs/merge.yaml"
    shell:
        "python workflow/scripts/merge_data.py --input_file1 {input.climate} --input_file2 {input.energy} --output {output}"

