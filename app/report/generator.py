from datetime import datetime


def generate_report(valuation_result):
    """
    Generate a valuation report in Markdown format.
    """

    summary = valuation_result["summary"]
    assets = valuation_result["assets"]

    lines = []

    lines.append("# Asset Valuation Report\n")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    lines.append("## Executive Summary\n")

    lines.append(f"- Total assets: {len(assets)}")
    lines.append(f"- Total replacement cost: €{summary['total_replacement_cost']:,.2f}")
    lines.append(f"- Total fair value: €{summary['total_fair_value']:,.2f}\n")

    lines.append("---\n")

    for asset in assets:

        lines.append(f"## {asset['name']}\n")

        lines.append(f"- Type: {asset['type']}")
        lines.append(f"- Location: {asset['location']}")
        lines.append(f"- Age: {asset['age_years']} years")
        lines.append(f"- Replacement Cost: €{asset['replacement_cost']:,.2f}")
        lines.append(f"- Depreciation: {asset['depreciation_rate']*100:.0f}%")
        lines.append(f"- Fair Value: €{asset['fair_value']:,.2f}")
        lines.append(f"- Insurance Value: €{asset['insurance_value']:,.2f}")
        lines.append(f"- Sources: {', '.join(asset['sources'])}")

        lines.append("\n---\n")

    return "\n".join(lines)


def save_report(report_text, output_path="outputs/report.md"):

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    return output_path