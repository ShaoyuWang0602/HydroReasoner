import re
from dataclasses import dataclass


STEP_RE = re.compile(r"^\s*([1-4])\.\s*(.*)\s*$")


# Prompt phrase -> normalized scene signal
SCENE_PHRASE_TO_SIGNAL = {
    "道路存在积水": "road_floodwater_present",
    "道路无积水": "road_no_floodwater",
    "仅有局部潮湿": "road_slight_wetness",
    "属于自然水体": "natural_water_body",
    "不属于自然水体": "not_natural_water_body",
}

# Prompt phrase -> KG reference/start node
REFERENCE_PHRASE_TO_NODE = {
    "参照物是行人": "pedestrian",
    "参照物是车辆": "vehicle",
    "参照物是路缘石": "curb",
    "参照物是电动车": "ebike",
    "参照物是交通锥": "traffic_cone",
    "无可靠参照物": "no_reliable_reference",
}

# Prompt phrase -> KG evidence node
EVIDENCE_PHRASE_TO_NODE = {
    "路面干燥": "dry_road_surface",
    "轻微潮湿": "slight_wetness",
    "水位低于脚踝": "water_below_ankle",
    "水位高于脚踝且低于小腿中部": "water_above_ankle_and_below_mid_calf",
    "水位接近小腿中部": "water_near_mid_calf",
    "水位高于小腿中部": "water_above_mid_calf",
    "水位低于车辆底盘": "water_below_vehicle_chassis",
    "水位高于车辆底盘且低于轮胎一半": "water_above_vehicle_chassis_and_below_half_tire",
    "水位接近轮胎一半": "water_near_half_tire",
    "水位高于轮胎一半": "water_above_half_tire",
    "水位低于路缘石上沿": "water_below_curb_top",
    "水位高于路缘石上沿": "water_above_curb_top",
    "路缘石未淹没": "curb_no_submerged",
    "路缘石完全淹没": "curb_fully_submerged",
    "水位低于电动车踏板": "water_below_ebike_footboard",
    "水位高于电动车踏板且低于车轮一半": "water_above_ebike_footboard_and_below_half_wheel",
    "水位高于电动车车轮一半": "water_above_ebike_half_wheel",
    "水位低于锥桶三分之一": "water_below_one_third_cone",
    "水位在锥桶三分之一到三分之二之间": "water_between_one_third_and_two_thirds_cone",
    "水位高于锥桶三分之二": "water_above_two_thirds_cone",
    "自然水体": "natural_water_body",
    "属于自然水体": "natural_water_body",
    "水面反光": "surface_reflection",
    "可见波纹": "visible_ripples",
    "水体浑浊": "turbid_water_body",
    "水流湍急": "strong_water_flow",
    "出现浪涌": "standing_waves",
}

# Prompt phrase -> KG depth node
DEPTH_PHRASE_TO_NODE = {
    "推断深度小于15厘米": "depth_lt_15cm",
    "推断深度为15到30厘米": "depth_15_30cm",
    "推断深度大于30厘米": "depth_gt_30cm",
}

# Prompt phrase -> normalized level label
LEVEL_PHRASE_TO_LEVEL = {
    "判断为1级": "1",
    "判断为2级": "2",
    "判断为3级": "3",
    "判断为4级": "4",
}

# English canonical phrases (prompts/system_prompt_en.txt). Matching is case-insensitive.
SCENE_PHRASE_TO_SIGNAL.update({
    "there is floodwater on the road": "road_floodwater_present",
    "there is no floodwater on the road": "road_no_floodwater",
    "only locally wet": "road_slight_wetness",
    "it is a natural water body": "natural_water_body",
    "it is not a natural water body": "not_natural_water_body",
})

REFERENCE_PHRASE_TO_NODE.update({
    "the reference object is a pedestrian": "pedestrian",
    "the reference object is a vehicle": "vehicle",
    "the reference object is a curb": "curb",
    "the reference object is an e-bike": "ebike",
    "the reference object is a traffic cone": "traffic_cone",
    "no reliable reference object": "no_reliable_reference",
})

EVIDENCE_PHRASE_TO_NODE.update({
    "dry road surface": "dry_road_surface",
    "slightly wet": "slight_wetness",
    "water below the ankle": "water_below_ankle",
    "water above the ankle and below mid-calf": "water_above_ankle_and_below_mid_calf",
    "water near mid-calf": "water_near_mid_calf",
    "water above mid-calf": "water_above_mid_calf",
    "water below the vehicle chassis": "water_below_vehicle_chassis",
    "water above the vehicle chassis and below half of the tire": "water_above_vehicle_chassis_and_below_half_tire",
    "water near half of the tire": "water_near_half_tire",
    "water above half of the tire": "water_above_half_tire",
    "water below the top of the curb": "water_below_curb_top",
    "water above the top of the curb": "water_above_curb_top",
    "curb not submerged": "curb_no_submerged",
    "curb fully submerged": "curb_fully_submerged",
    "water below the e-bike footboard": "water_below_ebike_footboard",
    "water above the e-bike footboard and below half of the wheel": "water_above_ebike_footboard_and_below_half_wheel",
    "water above half of the e-bike wheel": "water_above_ebike_half_wheel",
    "water below one third of the traffic cone": "water_below_one_third_cone",
    "water between one third and two thirds of the traffic cone": "water_between_one_third_and_two_thirds_cone",
    "water above two thirds of the traffic cone": "water_above_two_thirds_cone",
    "natural water body": "natural_water_body",
    "surface reflection": "surface_reflection",
    "visible ripples": "visible_ripples",
    "turbid water": "turbid_water_body",
    "rapid flow": "strong_water_flow",
    "surges": "standing_waves",
})

DEPTH_PHRASE_TO_NODE.update({
    "inferred depth below 15 cm": "depth_lt_15cm",
    "inferred depth 15 to 30 cm": "depth_15_30cm",
    "inferred depth above 30 cm": "depth_gt_30cm",
})

LEVEL_PHRASE_TO_LEVEL.update({
    "judged as level 1": "1",
    "judged as level 2": "2",
    "judged as level 3": "3",
    "judged as level 4": "4",
})

LEVEL_FALLBACK_RE = re.compile(r"([1-4])\s*级|level\s*([1-4])", re.IGNORECASE)

LOW_RISK_SURFACE_NODES = {
    "dry_road_surface",
    "slight_wetness",
    "natural_water_body",
}

SURFACE_STATE_NODES = {
    "dry_road_surface",
    "slight_wetness",
    "natural_water_body",
}

WATERLINE_RELATION_NODES = {
    "water_below_ankle",
    "water_above_ankle_and_below_mid_calf",
    "water_near_mid_calf",
    "water_above_mid_calf",
    "water_below_vehicle_chassis",
    "water_above_vehicle_chassis_and_below_half_tire",
    "water_near_half_tire",
    "water_above_half_tire",
    "water_below_curb_top",
    "water_above_curb_top",
    "curb_no_submerged",
    "curb_fully_submerged",
    "water_below_ebike_footboard",
    "water_above_ebike_footboard_and_below_half_wheel",
    "water_above_ebike_half_wheel",
    "water_below_one_third_cone",
    "water_between_one_third_and_two_thirds_cone",
    "water_above_two_thirds_cone",
}


# Environmental cues used when no reliable reference is available -> admissible depth nodes.
# Coarse cues map to two adjacent depth ranges.
ENV_CUE_TO_DEPTHS = {
    "surface_reflection": {"depth_lt_15cm"},
    "visible_ripples": {"depth_lt_15cm", "depth_15_30cm"},
    "turbid_water_body": {"depth_15_30cm", "depth_gt_30cm"},
    "strong_water_flow": {"depth_gt_30cm"},
    "standing_waves": {"depth_gt_30cm"},
}
ENV_CUE_NODES = set(ENV_CUE_TO_DEPTHS)


@dataclass
class ImplicitHydroKGParse:
    answer: str
    steps: dict[int, str]
    path_mode: str
    scene_signal: str
    reference_node: str
    evidence_node: str
    depth_node: str
    conclusion_level: str
    triples: list[tuple[str, str, str]]
    errors: list[str]
    soft_warnings: list[str]


def _normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n").strip()


def _canon(text: str) -> str:
    # Lower-case and collapse whitespace so English phrases match regardless of case and spacing.
    return re.sub(r"\s+", " ", text).lower()


def _fallback_level(text: str) -> str:
    match = LEVEL_FALLBACK_RE.search(text)
    return (match.group(1) or match.group(2)) if match else ""


def _extract_content_block(solution_str: str) -> str:
    assistant_content = solution_str.split("<|im_start|>assistant", 1)[-1]
    match = re.search(r"<think>\s*(.*?)\s*</think>", assistant_content, re.DOTALL)
    return match.group(1).strip() if match else ""


def _extract_answer_level(solution_str: str) -> str:
    assistant_content = solution_str.split("<|im_start|>assistant", 1)[-1]
    match = re.search(r"<answer>\s*(?:level\s*)?([1-4])\s*级?\s*</answer>", assistant_content, re.DOTALL | re.IGNORECASE)
    return match.group(1) if match else ""


def parse_structured_steps(content_text: str) -> tuple[dict[int, str], list[str]]:
    steps: dict[int, str] = {}
    errors: list[str] = []

    for raw_line in _normalize_text(content_text).split("\n"):
        line = raw_line.strip()
        if not line:
            continue
        match = STEP_RE.match(line)
        if not match:
            errors.append(f"step_line_parse:{line}")
            continue
        step_id = int(match.group(1))
        step_body = match.group(2).strip()
        if "：" in step_body:
            step_body = step_body.split("：", 1)[1].strip()
        elif ":" in step_body:
            step_body = step_body.split(":", 1)[1].strip()
        if step_id in steps:
            errors.append(f"step_duplicate:{step_id}")
            continue
        steps[step_id] = step_body

    if steps:
        expected = {1, 2, 3} if set(steps.keys()) == {1, 2, 3} else {1, 2, 3, 4}
        for step_id in sorted(expected):
            if step_id not in steps:
                errors.append(f"step_missing:{step_id}")
        if expected == {1, 2, 3} and 4 in steps:
            errors.append("step_unexpected:4")
    else:
        errors.append("step_missing:all")

    return steps, errors


def _match_phrase_value(text: str, phrase_map: dict[str, str], error_prefix: str) -> tuple[str, list[str]]:
    text = _canon(text)
    matched = [(phrase, value) for phrase, value in phrase_map.items() if phrase in text]
    # Several phrases may map to the same node (e.g. "属于自然水体" contains "自然水体"); count it once.
    if len({value for _, value in matched}) == 1:
        return matched[0][1], []
    if len(matched) == 0:
        return "", [f"{error_prefix}:none"]
    return "", [f"{error_prefix}:multiple"]


def _parse_scene_signal(text: str) -> tuple[str, list[str]]:
    # "不属于自然水体" contains "属于自然水体"; match the negated phrase first and mask it.
    text = _canon(text)
    matched = []
    if "不属于自然水体" in text:
        matched.append(("不属于自然水体", "not_natural_water_body"))
        text = text.replace("不属于自然水体", "")
    matched += [(phrase, value) for phrase, value in SCENE_PHRASE_TO_SIGNAL.items() if phrase in text]
    if not matched:
        return "", ["scene_phrase:none"]

    matched_values = {value for _, value in matched}
    if matched_values == {"road_floodwater_present", "not_natural_water_body"}:
        return "road_floodwater_present", []
    if matched_values == {"road_no_floodwater", "not_natural_water_body"}:
        return "road_no_floodwater", []
    if matched_values == {"road_slight_wetness", "not_natural_water_body"}:
        return "road_slight_wetness", []
    if matched_values == {"road_no_floodwater"}:
        return "road_no_floodwater", []
    if matched_values == {"road_slight_wetness"}:
        return "road_slight_wetness", []
    if matched_values == {"natural_water_body"}:
        return "natural_water_body", []
    if len(matched_values) == 1:
        return next(iter(matched_values)), []

    return "", ["scene_phrase:multiple"]


def _parse_short_conclusion_step(step_text: str) -> tuple[str, list[str]]:
    level, errors = _match_phrase_value(step_text, LEVEL_PHRASE_TO_LEVEL, "short_conclusion_level")
    if not level:
        fallback = _fallback_level(step_text)
        if fallback:
            level = fallback
            errors = []
    if level and level != "1":
        errors.append("short_conclusion_level:not_level1")
    return level, errors


def _parse_full_conclusion_step(step_text: str) -> tuple[str, str, list[str]]:
    errors: list[str] = []
    depth_node, depth_errors = _match_phrase_value(step_text, DEPTH_PHRASE_TO_NODE, "conclusion_depth")
    level, level_errors = _match_phrase_value(step_text, LEVEL_PHRASE_TO_LEVEL, "conclusion_level")
    if not level:
        fallback = _fallback_level(step_text)
        if fallback:
            level = fallback
            level_errors = []
    errors.extend(depth_errors)
    errors.extend(level_errors)
    return depth_node, level, errors


def _parse_evidence_node_with_soft_fallback(text: str, error_prefix: str) -> tuple[str, list[str], list[str]]:
    text = _canon(text)
    matched = [(phrase, value) for phrase, value in EVIDENCE_PHRASE_TO_NODE.items() if phrase in text]
    if not matched:
        return "", [f"{error_prefix}:none"], []
    if len({value for _, value in matched}) == 1:
        return matched[0][1], [], []

    values = [value for _, value in matched]
    surface_matches = [value for value in values if value in SURFACE_STATE_NODES and value != "natural_water_body"]
    waterline_matches = [value for value in values if value in WATERLINE_RELATION_NODES]

    if len(waterline_matches) == 1:
        soft = [f"{error_prefix}:surface_context_ignored"] if surface_matches else []
        return waterline_matches[0], [], soft

    if len(surface_matches) == 1 and len(waterline_matches) == 0:
        return surface_matches[0], [], [f"{error_prefix}:single_surface_from_multiple"]

    env_matches = [value for value in values if value in ENV_CUE_NODES]
    if len(env_matches) == 1 and len(waterline_matches) == 0:
        return env_matches[0], [], [f"{error_prefix}:single_env_cue_from_multiple"]

    return "", [f"{error_prefix}:multiple"], []


def build_candidate_triples(
    path_mode: str,
    scene_signal: str,
    reference_node: str,
    evidence_node: str,
    depth_node: str,
) -> list[tuple[str, str, str]]:
    triples: list[tuple[str, str, str]] = []

    if path_mode == "short":
        if scene_signal == "natural_water_body" or evidence_node == "natural_water_body":
            triples.append(("natural_water_region", "has_surface_state", "natural_water_body"))
            triples.append(("natural_water_body", "corrects_to", "level_1"))
            return triples

        if scene_signal == "road_slight_wetness" or evidence_node == "slight_wetness":
            triples.append(("road_surface", "has_surface_state", "slight_wetness"))
            triples.append(("slight_wetness", "supports", "level_1"))
            return triples

        if evidence_node == "dry_road_surface":
            triples.append(("road_surface", "has_surface_state", "dry_road_surface"))
            triples.append(("dry_road_surface", "supports", "level_1"))
            return triples

        if scene_signal == "road_no_floodwater":
            fallback_surface = evidence_node if evidence_node in LOW_RISK_SURFACE_NODES else "dry_road_surface"
            triples.append(("road_surface", "has_surface_state", fallback_surface))
            level_relation = "corrects_to" if fallback_surface == "natural_water_body" else "supports"
            triples.append((fallback_surface, level_relation, "level_1"))
            return triples

        return triples

    if reference_node == "no_reliable_reference":
        if evidence_node in ENV_CUE_NODES:
            triples.append(("no_reliable_reference", "has_env_cue", evidence_node))
            if depth_node in ENV_CUE_TO_DEPTHS[evidence_node]:
                triples.append((evidence_node, "indicates", depth_node))
        else:
            triples.append(("no_reliable_reference", "has_waterline_relation", "reliable_reference_missing"))
        if evidence_node in SURFACE_STATE_NODES:
            triples.append(("road_surface", "has_surface_state", evidence_node))

    elif evidence_node in SURFACE_STATE_NODES:
        triples.append(("road_surface", "has_surface_state", evidence_node))
    elif reference_node and evidence_node in WATERLINE_RELATION_NODES:
        kg_reference = reference_node
        if reference_node == "vehicle":
            if evidence_node in {"water_below_vehicle_chassis", "water_above_vehicle_chassis_and_below_half_tire"}:
                kg_reference = "vehicle_chassis"
            elif evidence_node in {"water_near_half_tire", "water_above_half_tire"}:
                kg_reference = "vehicle_tire"
        triples.append((kg_reference, "has_waterline_relation", evidence_node))

    if evidence_node and depth_node and evidence_node in WATERLINE_RELATION_NODES:
        if evidence_node not in {"curb_no_submerged", "curb_fully_submerged"}:
            triples.append((evidence_node, "indicates", depth_node))
        elif evidence_node == "curb_no_submerged" and depth_node == "depth_lt_15cm":
            triples.append(("curb_no_submerged", "supports", "depth_lt_15cm"))
        elif evidence_node == "curb_fully_submerged" and depth_node == "depth_15_30cm":
            triples.append(("curb_fully_submerged", "supports", "depth_15_30cm"))

    if depth_node:
        level_node = {"depth_lt_15cm": "level_2", "depth_15_30cm": "level_3", "depth_gt_30cm": "level_4"}.get(depth_node)
        if level_node:
            triples.append((depth_node, "corresponds_to", level_node))

    return triples


def parse_implicit_hydrokg_output(solution_str: str) -> ImplicitHydroKGParse:
    errors: list[str] = []
    soft_warnings: list[str] = []
    content_text = _extract_content_block(solution_str)
    answer = _extract_answer_level(solution_str)

    if not content_text:
        errors.append("content_missing")
    if not answer:
        errors.append("answer_missing")

    steps, step_errors = parse_structured_steps(content_text)
    errors.extend(step_errors)

    path_mode = "unknown"
    scene_signal = ""
    reference_node = ""
    evidence_node = ""
    depth_node = ""
    conclusion_level = ""

    if 1 in steps:
        scene_signal, scene_errors = _parse_scene_signal(steps[1])
        errors.extend(scene_errors)

    if set(steps.keys()) == {1, 2, 3}:
        path_mode = "short"
        evidence_node, evidence_errors, evidence_soft = _parse_evidence_node_with_soft_fallback(
            steps[2], "short_evidence_phrase"
        )
        errors.extend(evidence_errors)
        soft_warnings.extend(evidence_soft)
        conclusion_level, conclusion_errors = _parse_short_conclusion_step(steps[3])
        errors.extend(conclusion_errors)
    elif set(steps.keys()) == {1, 2, 3, 4}:
        path_mode = "full"
        reference_node, ref_errors = _match_phrase_value(steps[2], REFERENCE_PHRASE_TO_NODE, "reference_phrase")
        errors.extend(ref_errors)
        evidence_node, evidence_errors, evidence_soft = _parse_evidence_node_with_soft_fallback(
            steps[3], "evidence_phrase"
        )
        errors.extend(evidence_errors)
        soft_warnings.extend(evidence_soft)
        depth_node, conclusion_level, conclusion_errors = _parse_full_conclusion_step(steps[4])
        errors.extend(conclusion_errors)
    else:
        errors.append("path_mode:unsupported")

    if path_mode == "short" and evidence_node and evidence_node not in LOW_RISK_SURFACE_NODES:
        errors.append("short_path_evidence:non_low_risk")

    triples = build_candidate_triples(
        path_mode=path_mode,
        scene_signal=scene_signal,
        reference_node=reference_node,
        evidence_node=evidence_node,
        depth_node=depth_node,
    )

    return ImplicitHydroKGParse(
        answer=answer,
        steps=steps,
        path_mode=path_mode,
        scene_signal=scene_signal,
        reference_node=reference_node,
        evidence_node=evidence_node,
        depth_node=depth_node,
        conclusion_level=conclusion_level,
        triples=triples,
        errors=errors,
        soft_warnings=soft_warnings,
    )
