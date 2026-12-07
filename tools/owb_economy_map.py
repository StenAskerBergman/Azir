"""Generate Runeterra trade-centre startup from the evidenced candidate map.

The caller activates the returned scripted effect exactly once after the caps
world is enabled. Node growth and route creation are OWB's own effects.
"""
import json
from pathlib import Path

MAP = Path(__file__).resolve().parents[1] / "documentation/OWB Economy Trade Centres.json"


def build_map(outputs):
    data = json.loads(MAP.read_text(encoding="utf-8"))
    nodes = data["nodes"]
    ids = [node["state_id"] for node in nodes]
    if len(ids) != len(set(ids)) or not all(isinstance(i, int) and i > 0 for i in ids):
        raise ValueError("Invalid or duplicate trade-centre state IDs")
    lines = ["# Invoke once after activating the Runeterra caps world.",
             "owb_runeterra_initialize_trade_centres = {",
             "\tif = {",
             "\t\tlimit = { NOT = { has_global_flag = owb_runeterra_trade_centres_initialized } }",
             "\t\tset_global_flag = owb_runeterra_trade_centres_initialized"]
    for node in nodes:
        state = node["state_id"]
        level = node["economic_development_level"]
        if level not in (1.5, 3):
            raise ValueError(f"Unsupported OWB source development level: {level}")
        lines.extend([
            f'\t# {node["state_name"]} ({state})',
            f"\t{state} = {{",
            "\t\tadd_to_array = { array = global.nodes_states value = THIS.id }",
            f"\t\tset_variable = {{ economic_development_level = {level} }}",
            "\t\tset_state_flag = main_node_@CONTROLLER",
            "\t\tinitialize_nodes_member_states = yes",
            "\t\tCONTROLLER = { add_to_array = { array = state_controlled_nodes value = PREV.id } }",
            "\t\tupdate_node_progress = yes",
            "\t\tinitialize_node_level = yes",
            "\t\tupdate_node_base_value = yes",
            "\t}",
        ])
    lines.extend(["\t}", "}"])
    outputs["common/scripted_effects/owb_runeterra_trade_centres.txt"] = ("\n".join(lines) + "\n").encode("utf-8")


def validate_map(outputs):
    """Independently verify state evidence, OWB levels and emitted operation order."""
    import re
    data = json.loads(MAP.read_text(encoding="utf-8"))
    source = Path(data["source_startup"]).read_text(encoding="utf-8-sig")
    levels = {float(v) for v in re.findall(r"economic_development_level\s*=\s*([\d.]+)", source)}
    emitted = outputs["common/scripted_effects/owb_runeterra_trade_centres.txt"].decode("utf-8")
    order = ["global.nodes_states", "economic_development_level", "main_node_@CONTROLLER",
             "initialize_nodes_member_states", "state_controlled_nodes", "update_node_progress",
             "initialize_node_level", "update_node_base_value"]
    first_node = source[source.index("921 = {"):source.index("#### New Reno")]
    source_positions = [first_node.index(key) for key in order]
    if source_positions != sorted(source_positions):
        raise ValueError("Expected OWB source field ordering changed")
    for node in data["nodes"]:
        f = Path(node["history_file"])
        if not f.is_file():
            raise ValueError(f"Missing state evidence: {f}")
        state_text = re.sub(r"#.*", "", f.read_text(encoding="utf-8-sig", errors="replace"))
        if not re.search(r"\bid\s*=\s*" + str(node["state_id"]) + r"\b", state_text):
            raise ValueError(f"State ID does not match history: {f}")
        if float(node["economic_development_level"]) not in levels:
            raise ValueError(f"Level absent from OWB source: {node}")
        start = emitted.index(f'\t# {node["state_name"]} ({node["state_id"]})')
        block = emitted[start:emitted.index("\n\t}", start)]
        positions = [block.index(key) for key in order]
        if positions != sorted(positions):
            raise ValueError(f"Node setup order differs from OWB source: {node}")
    if "NOT = { has_global_flag = owb_runeterra_trade_centres_initialized }" not in emitted:
        raise ValueError("Missing idempotence guard")
    if emitted.count("{") != emitted.count("}"):
        raise ValueError("Unbalanced braces")


if __name__ == "__main__":
    result = {}
    build_map(result)
    validate_map(result)
    print("Trade-centre evidence, source levels and emitted ordering: PASS")
