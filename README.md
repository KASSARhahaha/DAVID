# DAVID

## 材料生成

仓库新增了一个简单脚本，可从 `PINN_Solver.ipynb` 自动提取核心 markdown 内容并整理为中文学习材料。

### 使用方式

```bash
python generate_materials.py PINN_Solver.ipynb -o MATERIALS.md --title "PINN 材料生成"
```

运行后会输出 `MATERIALS.md`。
