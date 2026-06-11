import subprocess
import sys
from pathlib import Path

import mini_starcode


def test_mini_starcode_module_and_public_exports():
    assert mini_starcode.StarCode is not None
    assert mini_starcode.FakeModelClient is not None
    assert not hasattr(mini_starcode, "MiniAgent")
    result = subprocess.run([sys.executable, "-m", "mini_starcode", "--help"], capture_output=True, text=True, check=True)
    assert "Teaching-sized StarCode agent harness" in result.stdout


def test_readme_main_mapping_points_to_existing_files():
    repo_root = Path(__file__).resolve().parents[3]
    main_files = [
        "starcode/cli.py",
        "starcode/runtime.py",
        "starcode/agent_loop.py",
        "starcode/context_manager.py",
        "starcode/providers/clients.py",
        "starcode/tool_executor.py",
        "starcode/tools.py",
        "starcode/task_state.py",
        "starcode/run_store.py",
        "starcode/workspace.py",
    ]
    for path in main_files:
        assert (repo_root / path).exists()
