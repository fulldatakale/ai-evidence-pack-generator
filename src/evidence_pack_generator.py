from pathlib import Path
from typing import Dict

def render_template(template_path: Path, context: Dict[str, str]) -> str:
    text = template_path.read_text(encoding="utf-8")
    for key, value in context.items():
        placeholder = "{{ " + key + " }}"
        text = text.replace(placeholder, str(value))
    return text

def main():
    base_dir = Path(__file__).resolve().parent.parent
    templates_dir = base_dir / "templates"
    output_dir = base_dir / "generated"
    output_dir.mkdir(exist_ok=True)

    context = {
        "model_name": "Biomy-H&E-TME-v1",
        "model_version": "1.0",
        "indication": "NSCLC",
        "n_samples": 250,
        "primary_metric_name": "AUROC",
        "primary_metric_value": 0.87,
        "feature_family": "TME spatial patterns",
        "explainability_method": "Exemplar heatmaps",
    }

    validation_tpl = templates_dir / "validation_summary_template.md"
    interp_tpl = templates_dir / "interpretability_template.md"

    validation_text = render_template(validation_tpl, context)
    interpret_text = render_template(interp_tpl, context)

    (output_dir / "validation_summary.md").write_text(validation_text, encoding="utf-8")
    (output_dir / "interpretability.md").write_text(interpret_text, encoding="utf-8")

    print("Generated evidence pack drafts in:", output_dir)

if __name__ == "__main__":
    main()
