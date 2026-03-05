#!/usr/bin/env python3
"""
将 data/ 目录下的数据转换为 Dify 知识库可导入格式

参考: data/README.md
- datasets/inquiries.csv: 咨询样本（用于参考，提取高频 Q→A 映射到 KB）
- knowledge/kb_articles.json: 主知识库（FAQ、流程、升级触发）
- scenarios/edge_cases.csv: 边界测试与升级规则
- scenarios/demo_flows.json: Demo 流程脚本

输出: data/dify_export/*.md  (Markdown，Dify 支持)
"""

import csv
import json
import os
from pathlib import Path
from typing import List, Optional

# 路径配置
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
DATA_DIR = PROJECT_ROOT / "data"
EXPORT_DIR = DATA_DIR / "dify_export"

# 输入文件
KB_ARTICLES = DATA_DIR / "knowledge" / "kb_articles.json"
INQUIRIES_CSV = DATA_DIR / "datasets" / "inquiries.csv"
EDGE_CASES = DATA_DIR / "scenarios" / "edge_cases.csv"
DEMO_FLOWS = DATA_DIR / "scenarios" / "demo_flows.json"


def ensure_export_dir():
    """确保输出目录存在"""
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)


def export_kb_articles(output_dir: Path) -> List[str]:
    """
    将 kb_articles.json 转为 Markdown
    按类别分文件，便于 Dify 分段检索
    """
    if not KB_ARTICLES.exists():
        print(f"⚠ 未找到 {KB_ARTICLES}")
        return []

    with open(KB_ARTICLES, "r", encoding="utf-8") as f:
        articles = json.load(f)

    # 按 category 分组
    by_category: dict[str, list[dict]] = {}
    for a in articles:
        cat = a.get("category", "General")
        by_category.setdefault(cat, []).append(a)

    created = []
    for category, items in by_category.items():
        safe_name = category.replace(" ", "_").replace("&", "and")
        out_path = output_dir / f"kb_{safe_name}.md"
        lines = [
            f"# {category} - FAQ & Process",
            "",
            "> 学生服务知识库，用于 RAG 检索与预解答。",
            "",
            "---",
            "",
        ]
        for art in items:
            lines.append(f"## {art.get('title', 'Untitled')} ({art.get('article_id', '')})")
            lines.append("")
            lines.append("**常见问题表述:**")
            for p in art.get("question_patterns", []):
                lines.append(f"- {p}")
            lines.append("")
            lines.append("**答复:**")
            lines.append(art.get("answer", "N/A"))
            lines.append("")
            steps = art.get("steps", [])
            if steps:
                lines.append("**流程步骤:**")
                for i, s in enumerate(steps, 1):
                    lines.append(f"{i}. {s}")
                lines.append("")
            triggers = art.get("escalation_trigger", [])
            if triggers:
                lines.append("**升级触发条件:**")
                for t in triggers:
                    lines.append(f"- {t}")
                lines.append("")
            links = art.get("related_links", [])
            if links:
                lines.append("**相关链接:** " + ", ".join(links))
            lines.append("")
            lines.append("---")
            lines.append("")

        out_path.write_text("\n".join(lines), encoding="utf-8")
        created.append(str(out_path))

    return created


def export_edge_cases(output_dir: Path) -> Optional[str]:
    """将 edge_cases.csv 转为升级规则与边界场景说明"""
    if not EDGE_CASES.exists():
        print(f"⚠ 未找到 {EDGE_CASES}")
        return None

    out_path = output_dir / "escalation_rules_and_edge_cases.md"
    lines = [
        "# 升级规则与边界场景",
        "",
        "> 以下场景需转人工处理，不可自动答复。",
        "",
        "## 升级条件速查",
        "",
    ]

    with open(EDGE_CASES, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    for r in rows:
        lines.append(f"### {r.get('case_id', '')} - {r.get('edge_type', '')}")
        lines.append("")
        lines.append(f"- **示例:** {r.get('message_summary', '')}")
        lines.append(f"- **预期类别:** {r.get('expected_category', '')}")
        lines.append(f"- **预期决策:** {r.get('expected_decision', '')}")
        lines.append(f"- **路由:** {r.get('expected_route', '')}")
        lines.append(f"- **优先级:** {r.get('priority', '')}")
        lines.append(f"- **原因:** {r.get('reason', '')}")
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    return str(out_path)


def export_demo_flows(output_dir: Path) -> Optional[str]:
    """将 demo_flows.json 转为 Demo 参考文档"""
    if not DEMO_FLOWS.exists():
        print(f"⚠ 未找到 {DEMO_FLOWS}")
        return None

    with open(DEMO_FLOWS, "r", encoding="utf-8") as f:
        flows = json.load(f)

    out_path = output_dir / "demo_scenarios_reference.md"
    lines = [
        "# Demo 场景参考",
        "",
        "> 三条主流程的输入与预期输出，用于验证系统行为。",
        "",
    ]

    for fl in flows:
        lines.append(f"## {fl.get('flow_id', '')} - {fl.get('name', '')}")
        lines.append("")
        lines.append(f"**目标:** {fl.get('goal', '')}")
        lines.append("")
        inp = fl.get("input", {})
        lines.append("**输入:**")
        lines.append(f"- 渠道: {inp.get('channel', '')}")
        lines.append(f"- 学生类型: {inp.get('student_type', '')}")
        lines.append(f"- 提问: {inp.get('message', '')}")
        lines.append("")
        exp = fl.get("expected_pipeline", {})
        lines.append("**预期:**")
        lines.append(f"- 类别: {exp.get('predicted_category', '')}")
        lines.append(f"- 决策: {exp.get('decision', '')}")
        if exp.get("kb_article_id"):
            lines.append(f"- 匹配 KB: {exp.get('kb_article_id', '')}")
        if exp.get("route"):
            lines.append(f"- 路由: {exp.get('route', '')}")
        if exp.get("escalation_reason"):
            lines.append(f"- 升级原因: {exp.get('escalation_reason', '')}")
        lines.append("")
        narr = fl.get("demo_narration", [])
        if narr:
            lines.append("**演示话术:**")
            for n in narr:
                lines.append(f"- {n}")
            lines.append("")
        lines.append("---")
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    return str(out_path)


def export_sample_qa_from_inquiries(output_dir: Path) -> Optional[str]:
    """
    从 inquiries.csv 提取高频 message，与 kb 意图做补充
    用于增强 RAG 对「学生真实问法」的召回
    """
    if not INQUIRIES_CSV.exists():
        print(f"⚠ 未找到 {INQUIRIES_CSV}")
        return None

    out_path = output_dir / "sample_inquiries_qa.md"
    lines = [
        "# 示例咨询问法",
        "",
        "> 学生真实提问样本，与知识库 FAQ 对应，辅助 RAG 语义匹配。",
        "",
    ]

    with open(INQUIRIES_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # 按 category 分组，取前 N 条
    by_cat: dict[str, list[str]] = {}
    for r in rows:
        cat = r.get("category", "Other")
        msg = r.get("message", "").strip()
        if not msg:
            continue
        by_cat.setdefault(cat, []).append(msg)

    for cat, messages in by_cat.items():
        lines.append(f"## {cat}")
        lines.append("")
        for m in messages[:8]:  # 每类最多 8 条
            lines.append(f"- {m}")
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    return str(out_path)


def main():
    ensure_export_dir()
    print("========================================")
    print("Data → Dify 知识库格式转换")
    print("========================================")
    print(f"输出目录: {EXPORT_DIR}")
    print()

    created = []
    created.extend(export_kb_articles(EXPORT_DIR))
    print(f"✓ KB 文章: 已生成 {len(created)} 个按类别 .md 文件")

    if p := export_edge_cases(EXPORT_DIR):
        created.append(p)
        print(f"✓ 升级规则: {p}")

    if p := export_demo_flows(EXPORT_DIR):
        created.append(p)
        print(f"✓ Demo 场景: {p}")

    if p := export_sample_qa_from_inquiries(EXPORT_DIR):
        created.append(p)
        print(f"✓ 示例咨询: {p}")

    print()
    print("----------------------------------------")
    print("导入 Dify 步骤:")
    print("1. 打开 Dify → 知识库 → 创建知识库")
    print("2. 选择「上传文件」")
    print(f"3. 从 {EXPORT_DIR} 选择 .md 文件上传（优先上传 kb_*.md）")
    print("4. 等待解析与 embedding 完成")
    print("========================================")


if __name__ == "__main__":
    main()
