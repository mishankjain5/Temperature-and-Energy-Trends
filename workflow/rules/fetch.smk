rule fetch_climate_data:
    output:
        expand("{climate_raw_dir}/month_{month:02d}_raw.csv", climate_raw_dir=config["paths"]["raw_climate_dir"], month=range(1, 13))
    conda:
        "../envs/fetch.yaml"
    shell:
        "python workflow/scripts/fetch_climate_data.py --output {config[paths][raw_climate_dir]}"
