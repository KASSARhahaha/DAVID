#!/usr/bin/env python3
"""Generate concise Chinese learning materials from a Jupyter notebook."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable


def iter_markdown_cells(notebook_data: dict) -> Iterable[str]:
    for cell in notebook_data.get("cells", []):
        if cell.get("cell_type") != "markdown":
            continue
        source = "".join(cell.get("source", []))
        cleaned = "\n".join(line.rstrip() for line in source.splitlines()).strip()
        if cleaned:
            yield cleaned


def build_material(markdown_cells: list[str], title: str) -> str:
    sections = [
        f"# {title}",
        "",
        "## 学习目标",
        "- 理解 PINN（Physics-Informed Neural Network）在偏微分方程求解中的核心思路。",
        "- 掌握从数据采样、网络搭建、损失构造到训练与可视化的完整流程。",
        "- 能够迁移该流程到参数识别等扩展场景。",
        "",
        "## 核心知识点",
    ]

    for idx, cell in enumerate(markdown_cells[:12], 1):
        line = cell.replace("\n", " ")
        line = " ".join(line.split())
        sections.append(f"{idx}. {line}")

    sections.extend(
        [
            "",
            "## 建议实践步骤",
            "1. 先运行数据生成单元，观察配点（collocation points）分布。",
            "2. 逐步执行网络定义、损失与梯度计算代码，确认张量维度一致。",
            "3. 记录不同 epoch 下损失曲线，比较学习率策略对收敛的影响。",
            "4. 尝试修改方程参数，观察 PINN 的泛化与参数识别能力。",
            "",
            "## 复习问答",
            "- 为什么 PINN 可以在少量监督数据下学习 PDE 解？",
            "- 物理残差损失和边界/初值损失在训练中如何平衡？",
            "- L-BFGS 与 Adam 在该任务中的优劣分别是什么？",
        ]
    )

    return "\n".join(sections) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="从 Jupyter Notebook 生成中文学习材料")
    parser.add_argument("notebook", type=Path, help="输入 notebook 路径")
    parser.add_argument("-o", "--output", type=Path, default=Path("MATERIALS.md"), help="输出 markdown 文件")
    parser.add_argument("--title", default="PINN 学习材料", help="材料标题")
    args = parser.parse_args()

    with args.notebook.open("r", encoding="utf-8") as f:
        notebook_data = json.load(f)

    markdown_cells = list(iter_markdown_cells(notebook_data))
    material = build_material(markdown_cells, args.title)

    args.output.write_text(material, encoding="utf-8")
    print(f"已生成材料：{args.output}")


if __name__ == "__main__":
    main()
