# 15 · Examples a sparse feature misses

**稀疏特征漏掉的样本**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#15) · Python 3.12 · Standard library · 标准库

某个单元激活最高的四个词是 axe、ant、ago、art。你给它取名「首字母 a」。下一步最值得查的词，恰好是它从未点亮的那些。

The four strongest activations belong to axe, ant, ago and art. You name the unit “starts with a.” Some of its most informative examples are words on which it stayed silent.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO pred`。对每个词，把两项特征投到读出向量 w 上，得分达到阈值 t 时预测为正。 将 `todo("pred")` 替换为你的表达式。

Find `# TODO pred` in `lab.py`. For each word project the feature pair onto w and predict positive at or above threshold t. Replace `todo("pred")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

改随机种子，哪些计数固定，哪些波动？

Change the random seed. Which counts vary?

```bash
uv run --locked python lab.py --seed 19
```

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
