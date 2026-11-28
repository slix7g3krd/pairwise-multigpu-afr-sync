# pairwise-multigpu-afr-sync

## 领域

游戏、图形与多媒体

## 主题

双 GPU 交替帧渲染的跨适配器同步

## 说明

跨适配器同步、围栏等待完成、资源镜像。

初始状态下 `graphics/multigpu.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
