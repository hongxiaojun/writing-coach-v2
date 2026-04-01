#!/usr/bin/env python3
"""
Trigger evaluator for writing-coach skill
Determines if this skill should handle the user request
"""

import re
import json
import sys

def evaluate_trigger(user_input: str) -> dict:
    """
    Evaluate if user input should trigger writing-coach skill

    Returns:
        dict with 'should_trigger' (bool) and 'confidence' (float)
    """
    trigger_phrases = [
        r"想写文章",
        r"打磨.*想法",
        r"梳理.*思路",
        r"帮我写",
        r"写成文章",
        r"写成.*文",
        r"能不能写成",
        r"整理.*文章",
        r"润色.*文章",
        r"修改.*文章",
    ]

    # Check for explicit trigger phrases
    for phrase in trigger_phrases:
        if re.search(phrase, user_input):
            return {
                "should_trigger": True,
                "confidence": 0.9,
                "matched_phrase": phrase
            }

    # Check for writing context in fragmented discussion
    writing_context_indicators = [
        r"开头怎么写",
        r"标题.*好",
        r"结构.*怎么",
        r"金句",
        r"观点.*展开",
        r"文章.*框架",
    ]

    context_matches = sum(1 for pattern in writing_context_indicators if re.search(pattern, user_input))
    if context_matches >= 2:
        return {
            "should_trigger": True,
            "confidence": 0.7,
            "reason": "multiple writing context indicators"
        }

    return {
        "should_trigger": False,
        "confidence": 0.0,
        "reason": "no writing-related triggers found"
    }

if __name__ == "__main__":
    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
    else:
        user_input = input("Enter user input to evaluate: ")

    result = evaluate_trigger(user_input)
    print(json.dumps(result, ensure_ascii=False, indent=2))
