# JLU-旷课也能学

一个偏实用的 JLU 学习辅助工具仓库。

这个仓库当前主要服务的目标：把学在吉大里的课程**字幕**稳定导出来，再进一步规范化为纯文本：移除字幕序号、时间戳 cue 行（`00:00:00.000 --> ...`）以及对应的空白分隔，只保留**正文内容**

# Insight 

+ LLM具备强大的文本理解能力

+ 老师一堂课讲述90min，按每200字/min计算，一堂课共**1.8w字**，对于当前第一梯队的AI，如Claude、Qwen等，上下文足以容纳

何不借助AI的原生文本能力理解课程？

## 示例文件

字幕提取后，可以和AI多轮对话，亦或者 ----
这是我把提取出的字幕喂给notionAI得到的PDF：

- [examples/概率论第三课.pdf](./examples/%E6%A6%82%E7%8E%87%E8%AE%BA%E7%AC%AC%E4%B8%89%E8%AF%BE.pdf)

话不多说，开始尝试吧。

## How to Get Started

### 1. Clone 仓库并配置环境

```bash
git clone <your-repo-url>
cd JLU-course-dumper-skill
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install requests browser_cookie3
```

这套工具当前默认复用**本机 Chrome 的登录态**。

所以在跑脚本之前，先确认你已经在 Chrome 里手动登录过`ilearnres.jlu.edu.cn`

### 2. 让你的 AI agent 读取 skill，并给它课程链接

可以直接这样描述：

```text
读取 skill/jlu-subtitle-export/SKILL.md。
用这个 skill 处理下面这个课程链接，只导出字幕、清洗成纯文本、输出文件路径和元数据，不要读正文内容。
<课程链接>
```

## License

MIT
