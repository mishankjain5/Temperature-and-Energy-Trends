rule process_climate_data:
    input:
        expand("{climate_raw_dir}/month_{month:02d}_raw.csv", climate_raw_dir=config["paths"]["raw_climate_dir"], month=range(1, 13))
    output:
        config["paths"]["processed_climate"]
    conda:
        "../envs/process.yaml"
    shell:
        "python workflow/scripts/process_climate_data.py --input_file {config[paths][raw_climate_dir]} --output {output}"

rule process_energy_data:
    input:
        config["paths"]["raw_energy_file"]
    output:
        config["paths"]["processed_energy"]
    conda:
        "../envs/process.yaml"
    shell:
        "python workflow/scripts/process_energy_data.py --input_file {input} --output {output}"
