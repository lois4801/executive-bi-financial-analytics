import json

from executive_bi_financial_analytics.cli import main


def test_cli_outputs(tmp_path, capsys):
    assert main(["--out", str(tmp_path), "--format", "json"]) == 0
    payload = json.loads((tmp_path / "executive_bi_report.json").read_text())
    assert payload["synthetic"] is True
    assert (tmp_path / "semantic" / "tableau_schema.yaml").exists()
    printed = json.loads(capsys.readouterr().out)
    assert printed["application_count"] == 800


