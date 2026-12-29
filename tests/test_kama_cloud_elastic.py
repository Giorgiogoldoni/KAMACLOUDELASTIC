import importlib.util
from pathlib import Path

import pandas as pd

from predictorchatgpt.shadow_io import read_csv_or_empty

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "backtest_kama_cloud_red_contraction_tranches.py"
SPEC = importlib.util.spec_from_file_location("kama_cloud_elastic", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_elastic_two_tranche_entry_pauses_on_expansion_and_completes_on_green():
    dates = pd.bdate_range("2025-01-01", periods=10)
    signals = pd.DataFrame({
        "open": [100.0] * 10,
        "close": [100.0] * 10,
        "width": [0.20, 0.19, 0.18, 0.19, 0.17, 0.16, 0.15, 0.14, 0.13, 0.12],
        "colour": [-1, -1, -1, -1, -1, 1, 1, -1, -1, -1],
        "first_narrow": [False, False, True, False, True, False, True, False, True, False],
        "narrowing": [False, False, True, False, True, True, True, True, True, True],
        "green_transition": [False, False, False, False, False, True, False, False, False, False],
        "red_transition": [False, False, False, False, False, False, False, True, False, False],
    }, index=dates)

    stats, events = MODULE.simulate(signals, "TEST", 2)

    assert list(events.reason) == [
        "red_contraction_tranche_1_of_2",
        "red_contraction_tranche_2_of_2",
        "green_confirmation_add_50",
        "green_contraction_sell_50",
        "red_confirmation_exit",
    ]
    assert list(events.new_position) == [0.25, 0.5, 1.0, 0.5, 0.0]
    assert stats["transactions"] == 5
    assert stats["blocked_reentry_signals"] == 1



def test_shadow_ledger_reader_handles_missing_and_zero_byte_files(tmp_path):
    columns = ["ticker", "policy", "execution_date", "reason"]
    missing = tmp_path / "missing.csv"
    empty = tmp_path / "empty.csv"
    empty.write_text("", encoding="utf-8")

    assert list(read_csv_or_empty(missing, columns).columns) == columns
    assert list(read_csv_or_empty(empty, columns).columns) == columns

    populated = tmp_path / "populated.csv"
    pd.DataFrame([{"ticker": "IWMO.MI", "policy": "full_red",
                   "execution_date": "2026-12-28", "reason": "red_full_exit"}]).to_csv(
        populated, index=False
    )
    loaded = read_csv_or_empty(populated, columns)
    assert len(loaded) == 1
    assert loaded.iloc[0]["ticker"] == "IWMO.MI"


def test_daily_operation_action_labels_are_based_on_position_change():
    import importlib.util
    path = Path(__file__).resolve().parents[1] / "scripts" / "daily_operations.py"
    import sys
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("daily_operations", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert module.action_label(0.0, 0.25) == "ACQUISTO"
    assert module.action_label(0.25, 0.50) == "INCREMENTO"
    assert module.action_label(1.0, 0.75) == "RIDUCI"
    assert module.action_label(0.50, 0.50) == "MANTIENI"
