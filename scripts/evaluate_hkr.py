#!/usr/bin/env python3
"""
HKR+R Quality Evaluation Script
Evaluates article content across Happiness, Knowledge, Resonance, Rhythm dimensions
"""

import re
import json
from typing import Dict, List

class HKRREvaluator:
    """HKR+R Quality Evaluator"""

    def __init__(self):
        self.checklists = {
            "happiness": self._check_happiness,
            "knowledge": self._check_knowledge,
            "resonance": self._check_resonance,
            "rhythm": self._check_rhythm,
        }

    def evaluate(self, content: str, platform: str = "general") -> Dict:
        """
        Evaluate content across HKR+R dimensions

        Args:
            content: Article text content
            platform: Target platform (wechat, xiaohongshu, twitter, general)

        Returns:
            Dict with scores and feedback for each dimension
        """
        results = {}

        for dimension, check_func in self.checklists.items():
            results[dimension] = check_func(content, platform)

        return results

    def _check_happiness(self, content: str, platform: str) -> Dict:
        """Check Happiness dimension"""
        score = 0
        highlights = []
        suggestions = []

        # Check for engaging opening
        opening_hooks = [
            r"[？?！!]",
            r"大家.*有没有",
            r"你知道吗",
            r".*呢\?",
            r"举个.*例子",
        ]
        if any(re.search(pattern, content[:100]) for pattern in opening_hooks):
            score += 2
            highlights.append("开头有钩子，能吸引注意")

        # Check for conversational tone
        if re.search(r"[你我大家]们", content):
            score += 1
            highlights.append("使用第二人称，亲切感强")

        # Check for humor/witty expressions
        humor_patterns = [
            r"[哈哈呵呵]",
            r".*[😂🤭]",
            r".*(开玩笑|说真的|说个笑话)",
        ]
        if any(re.search(pattern, content) for pattern in humor_patterns):
            score += 1
            highlights.append("有幽默元素")

        # Check for relatable scenarios
        if re.search(r"(日常生活|工作|学习|经历)", content):
            score += 1
            highlights.append("有生活化场景")

        # Suggestions
        if score < 3:
            suggestions.append("可以加入更轻松的开场白或风趣的比喻")

        # Normalize to 5 stars
        stars = min(5, max(1, round(score * 5 / 6)))

        return {
            "score": score,
            "stars": f"{'⭐' * stars}{'☆' * (5 - stars)}",
            "highlights": highlights,
            "suggestions": suggestions
        }

    def _check_knowledge(self, content: str, platform: str) -> Dict:
        """Check Knowledge dimension"""
        score = 0
        highlights = []
        suggestions = []

        # Check for clear information structure
        if re.search(r"(首先|其次|最后|第一|第二|一方面|另一方面)", content):
            score += 2
            highlights.append("逻辑结构清晰")

        # Check for examples/cases
        if re.search(r"(例如|比如|举个.*例子|具体.*案例)", content):
            score += 2
            highlights.append("有具体案例支撑")

        # Check for analogies/metaphors
        if re.search(r"(像|如同|仿佛|好比| analogous to)", content):
            score += 1
            highlights.append("使用类比/比喻帮助理解")

        # Check for modular content
        paragraphs = content.split('\n\n')
        if len(paragraphs) >= 5:
            score += 1
            highlights.append("内容模块化，易于消化")

        # Suggestions
        if "例如" not in content and "比如" not in content:
            suggestions.append("建议加入具体例子让观点更易懂")

        # Normalize to 5 stars
        stars = min(5, max(1, round(score * 5 / 6)))

        return {
            "score": score,
            "stars": f"{'⭐' * stars}{'☆' * (5 - stars)}",
            "highlights": highlights,
            "suggestions": suggestions
        }

    def _check_resonance(self, content: str, platform: str) -> Dict:
        """Check Resonance dimension"""
        score = 0
        highlights = []
        suggestions = []

        # Check for emotional language
        emotional_words = [
            r"(焦虑|担心|害怕|期待|渴望|希望|梦想|热爱)",
            r"(感动|温暖|痛苦|挣扎|成长|改变)",
            r"(我们.*都|你.*也|大家.*都)",
        ]
        emotional_matches = sum(1 for pattern in emotional_words if re.search(pattern, content))
        if emotional_matches >= 2:
            score += 2
            highlights.append(f"有{emotional_matches}处情感化表达")

        # Check for storytelling
        if re.search(r"(故事|经历|当时|那天|那一刻)", content):
            score += 2
            highlights.append("有叙事/故事元素")

        # Check for inner monologue
        if re.search(r"('.*?'|\".*?\"|心里想|脑海中)", content):
            score += 1
            highlights.append("有内心独白展现情感深度")

        # Check for pain points/anxiety
        pain_point_patterns = [
            r"(烦恼|困扰|纠结|挣扎|矛盾)",
            r"(不知道.*怎么办|迷茫|困惑)",
        ]
        if any(re.search(pattern, content) for pattern in pain_point_patterns):
            score += 1
            highlights.append("触及读者常见困境或焦虑")

        # Suggestions
        if score < 3:
            suggestions.append("可以加入个人故事或具体场景让读者感同身受")

        # Normalize to 5 stars
        stars = min(5, max(1, round(score * 5 / 7)))

        return {
            "score": score,
            "stars": f"{'⭐' * stars}{'☆' * (5 - stars)}",
            "highlights": highlights,
            "suggestions": suggestions
        }

    def _check_rhythm(self, content: str, platform: str) -> Dict:
        """Check Rhythm dimension"""
        score = 0
        highlights = []
        suggestions = []

        # Check for varied paragraph lengths
        paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
        if len(paragraphs) >= 3:
            para_lengths = [len(p) for p in paragraphs]
            length_variance = max(para_lengths) - min(para_lengths)
            if length_variance > 100:
                score += 1
                highlights.append("段落长度有变化，节奏明快")

        # Check for emphasis (standalone sentences)
        short_lines = [p for p in paragraphs if len(p) < 50]
        if len(short_lines) >= 2:
            score += 2
            highlights.append(f"有{len(short_lines)}处短句强调")

        # Check for transitions
        transitions = [
            r"(但|但是|然而|不过|可是)",
            r"(而且|此外|另外|同时)",
            r"(因此|所以|综上)",
        ]
        transition_count = sum(1 for pattern in transitions if re.search(pattern, content))
        if transition_count >= 3:
            score += 1
            highlights.append(f"有{transition_count}处过渡词，连接自然")

        # Check for highlight/key sentences
        if re.search(r"(\*\*.*?\*\*|「.*?」|'.*?')", content):
            score += 1
            highlights.append("有关键句强调")

        # Platform-specific rhythm
        if platform == "twitter":
            if len(paragraphs) > 0:
                avg_para_len = sum(len(p) for p in paragraphs) / len(paragraphs)
                if avg_para_len < 100:  # Twitter prefers short paragraphs
                    score += 1
                    highlights.append("段落长度适合推特快节奏")

        # Suggestions
        if score < 3:
            suggestions.append("建议使用长短句结合，关键句单独成段")

        # Normalize to 5 stars
        stars = min(5, max(1, round(score * 5 / 7)))

        return {
            "score": score,
            "stars": f"{'⭐' * stars}{'☆' * (5 - stars)}",
            "highlights": highlights,
            "suggestions": suggestions
        }

def format_evaluation_report(results: Dict) -> str:
    """Format HKR+R evaluation results as markdown"""
    report = ["## HKR+R 内容质量检查\n"]

    dimension_names = {
        "happiness": "Happiness（快乐）",
        "knowledge": "Knowledge（知识）",
        "resonance": "Resonance（共鸣）",
        "rhythm": "Rhythm（节奏）"
    }

    for key, name in dimension_names.items():
        result = results[key]
        report.append(f"### ✅ {name} {result['stars']}")
        report.append(f"- 评分：{result['score']}/6")
        if result['highlights']:
            report.append(f"- 亮点：{', '.join(result['highlights'])}")
        if result['suggestions']:
            report.append(f"- 改进建议：{result['suggestions'][0]}")
        report.append("")

    return "\n".join(report)

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        content = sys.argv[1]
        platform = sys.argv[2] if len(sys.argv) > 2 else "general"
    else:
        content = input("Enter article content to evaluate: ")
        platform = input("Enter platform (wechat/xiaohongshu/twitter/general): ")

    evaluator = HKRREvaluator()
    results = evaluator.evaluate(content, platform)
    print(format_evaluation_report(results))
