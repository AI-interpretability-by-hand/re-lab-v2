# V2 · Shared keys and values in MHA, GQA and MQA

**MHA、GQA 与共享的键值头**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#V2) · Python 3.12 · NumPy 2.3.5

给缓存中一个值向量加 4，四个查询头依次改变了 3、2、0、0。为什么一次修改有两个读者？如果把同一个键从句首搬到句尾，还会得到这四个数吗？

Add four to a value in the cache. Four query heads change by 3, 2, 0 and 0. Why does one edit have two readers? Would moving a key from the first position to the last keep these numbers intact?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO group`。将四个连续编号的查询头等分到 n_kv 个 KV 头上，返回每个查询头对应的整数编号。 将 `todo("group")` 替换为你的表达式。

Find `# TODO group` in `lab.py`. Partition four consecutive query heads equally among n_kv KV heads and return their integer group indices. Replace `todo("group")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

把旋转后的键换回原位置的键，哪个头的响应改变了？

Which head changes after you replace the rotated key?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
