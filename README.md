# 工业设计评审 Skill

**从一张产品草图，得到下一次打样要回答的问题。**

Industrial Design Evaluator helps you compare physical product concepts, separate observations from assumptions, and choose what to prototype next. [English quick start](#english-quick-start)

![两款灯的操作面板对比。A 用一枚触摸键切换档位，B 用独立开关和旋钮。](lamp-study.svg)

## 先试一个问题

> 宿舍熄灯后，哪款床头灯更容易单手关掉？A 用一枚触摸键按“关 → 低 → 中 → 高 → 关”循环。B 用独立开关和亮度旋钮。目前只有操作说明。请比较两款，推荐先打样哪款，并告诉我怎么验证。

**先打样 B，保留 A 作对照。** 从中亮度关灯，A 会先跳到高亮，B 按一次开关就能关灯。但黑暗中能否摸对开关还没验证。用两块等大的面板，让试用者轮流闭眼操作，记下首次命中和误触情况。

这里能比较的是操作逻辑。材料、按键手感和制造条件尚不清楚，所以先留空，不算总分。[查看完整示例与第二个评审场景](examples.md)

## 用起来

**不安装也可以试。** 将 [SKILL.md](SKILL.md) 和 [scoring-rubric.md](scoring-rubric.md) 一起交给能读取文件的 AI 助手，再发送上面的问题。需要评图时请使用支持图片的模型。

**在 Codex 中使用。** [下载 ZIP](https://github.com/yuanzhiwen79/industrial-design-evaluator/archive/refs/heads/main.zip)，解压后把包含 `SKILL.md` 的文件夹改名为 `industrial-design-evaluator`，放进项目的 `.agents/skills/` 目录。也可以在项目根目录用 Git 安装。

```sh
git clone https://github.com/yuanzhiwen79/industrial-design-evaluator.git .agents/skills/industrial-design-evaluator
```

然后附上草图、渲染图或产品说明，输入以下请求。若技能列表未刷新，可重启 Codex。[官方安装说明](https://learn.chatgpt.com/docs/build-skills)

```text
$industrial-design-evaluator
请对比这两款设计。目标用户是______，使用场景是______。
我想决定______。请保留______，先指出最影响使用的一处问题，
标明哪些是从图上看到的，哪些还需验证，并设计一次简单的试验。
```

## 什么情况下适合用

| 你手上有什么 | 可以先做什么 |
| --- | --- |
| 一张概念草图 | 找出用户操作时最可能卡住的地方，明确要补画哪个视角 |
| 两到三个备选方案 | 在相同任务下对比，给出打样顺序和改变推荐的条件 |
| 实物样件与测试记录 | 对照六项指标复盘，把下一轮改动排出先后 |

六项指标为造型、功能、色彩材料与表面处理（CMF）、人机工效、用户体验和生产工艺。[评分细则](scoring-rubric.md) 说明了每项的权重和所需证据。评审适用于设计讨论，不能替代安全测试、工程验证或合规认证。

## 可选的本地计分工具

`score.py` 只计算已给出的六项分数，不会识图或调用模型。使用 Python 3.9 及以上版本，无需安装第三方库。在仓库目录运行以下命令。

```sh
python score.py 8 9 7 8 9 7
python score.py 8 9 - 8 9 -
python -m unittest -v
```

第一行得到 **8.1 / 10**。第二行提示 CMF 和生产工艺待验证。第三行运行自动化测试。

## 反馈与使用许可

欢迎在 [Issues](https://github.com/yuanzhiwen79/industrial-design-evaluator/issues) 里分享可公开的简化案例、你遇到的误判和想补充的证据。请隐去客户、受试者与未公开项目的信息。项目采用 [MIT 许可](LICENSE)。

## English quick start

Clone this repository into `.agents/skills/industrial-design-evaluator` inside your project. Alternatively, attach `SKILL.md` and `scoring-rubric.md` to a file-capable assistant. Ask in English for an English review.

> $industrial-design-evaluator Compare these two bedside lamp concepts for one-handed use in the dark. Keep the housing unchanged. Identify what the drawings show, what remains uncertain, and one test that could change your recommendation.

The optional Python calculator uses six scores in this order — form, function, CMF, ergonomics, user experience and manufacturing. Enter `-` for missing evidence to withhold the total.
