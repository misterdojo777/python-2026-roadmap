import importlib.util
from pathlib import Path



def load_examples_module() -> object:
    spec = importlib.util.spec_from_file_location(
        "file_io_examples",
        Path(__file__).parents[1] / "examples.py",
    )
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)  # executes module (examples are idempotent)
    return module


MODULE = load_examples_module()


def test_process_log_file_counts() -> None:
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        log_file = td_path / "app.log"
        content = """ERROR: Database connection failed
INFO: Starting application
ERROR: Invalid user input
WARNING: Low memory
ERROR: Database connection failed
"""
        log_file.write_text(content, encoding="utf-8")

        counts = MODULE.process_log_file(log_file)
        assert counts["ERROR"] == 3
        assert all(isinstance(v, int) for v in counts.values())


def test_process_log_file_no_errors() -> None:
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        log_file = td_path / "app2.log"
        log_file.write_text("INFO: ok\nINFO: still ok\n", encoding="utf-8")

        counts = MODULE.process_log_file(log_file)
        assert counts == {}
