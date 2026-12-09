# keep(document, record) -> bool
# Selection filters for scripts/prepare_data.py ("filter": "my_filters:<function>"). A filter only SELECTS rows of a
# catalog dataset: it never changes a document (no synthetic data).


def gsm8k_le2_calls(document, record):
    """H5: keep the GSM8K train problems solved with 1 or 2 calculator calls.
    Why: gsm8k_easy = GSM8K test problems with <= 2 calculation steps (tasks/eval_suite.py), and arithmetic needs
    "compute once, then stop with ####". Selecting the short train solutions matches the evaluated distribution."""
    assistant = document["messages"][-1]["content"]
    if not isinstance(assistant, list):
        return False
    n_calls = sum(1 for part in assistant if part.get("type") == "python")
    return 1 <= n_calls <= 2
