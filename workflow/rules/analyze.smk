rule analyze_temp_vs_energy:
    input:
        config["paths"]["merged_data"]
    output:
        config["paths"]["result_temp_vs_energy"]
    conda:
        "../envs/analyze.yaml"
    shell:
        "python workflow/scripts/analyze_temp_vs_energy.py --input_file {input} --output {output}"

rule analyze_monthly:
    input:
        config["paths"]["merged_data"]
    output:
        config["paths"]["result_monthly"]
    conda:
        "../envs/analyze.yaml"
    shell:
        "python workflow/scripts/analyze_monthly_energy_vs_temp.py --input_file {input} --output {output}"

rule analyze_seasonal:
    input:
        config["paths"]["merged_data"]
    output:
        config["paths"]["result_seasonal"]
    conda:
        "../envs/analyze.yaml"
    shell:
        "python workflow/scripts/analyze_seasonal_trends.py --input_file {input} --output {output}"
