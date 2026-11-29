import re


ANSWER_RE = re.compile(r"<answer>\s*(.*?)\s*</answer>", re.DOTALL)


def extract_assistant_content(solution_str: str) -> str:
    return solution_str.split("<|im_start|>assistant", 1)[-1]
