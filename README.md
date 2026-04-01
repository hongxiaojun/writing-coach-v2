# Writing Coach v2.0

**对话式写作教练** - 通过 HKR+R 质量体系帮助您将零散想法打磨成完整文章。

## 🎯 核心特性

- **HKR+R 质量体系**：快乐、知识、共鸣、节奏四维度质量把控
- **多平台支持**：微信公众号、小红书、推特X
- **类比修辞系统**：《围城》式精妙类比创作
- **对话式引导**：从零碎想法到完整文章的陪伴式打磨

## 🚀 快速开始

### 使用方式

直接说：
- "我想写一篇关于定投的文章"
- "帮我打磨这个想法"
- "梳理一下这个思路"

### 工作流程

```
零碎想法 → 深度对话 → 框架搭建 → 内容打磨 → HKR+R检查 → 平台化输出
```

## 📦 项目结构

```
writing-coach-v2/
├── SKILL.md                 # 核心逻辑（80行）
├── agents/interface.yaml      # 接口定义
├── scripts/
│   ├── trigger_eval.py      # 触发检测
│   └── evaluate_hkr.py       # HKR+R评分
├── references/
│   ├── hkr_r_guide.md       # 质量体系指南
│   └── analogy_system.md    # 类比创作指南
├── README.md                 # 本文件
├── SUMMARY.md                # 快速开始
├── COMPARISON.md             # 改进对比
└── REPORT.md                 # 改进报告
```

## 🎨 HKR+R 质量体系

### Happiness（快乐）⭐
让读者感到愉悦和轻松
- 开篇有钩子
- 语言口语化
- 有幽默元素

### Knowledge（知识）📚
传递有价值的信息
- 逻辑清晰
- 通俗化表达
- 案例支撑

### Resonance（共鸣）❤️
引发情感共鸣
- 真实场景
- 情感化语言
- 痛点触达

### Rhythm（节奏）🎵
控制节奏提升体验
- 段落长短变化
- 关键句强调
- 流畅过渡

## 📱 平台支持

### 微信公众号
- 字数：1000-1500字
- 特点：标题制造悬念，小标题分隔，金句密度高

### 小红书
- 字数：400-600字
- 特点：emoji丰富，口语化，结论先行

### 推特X
- 字数：长文不限
- 特点：短段落，快节奏，数字列表

## 🔧 安装使用

### 替换现有版本

```bash
# 备份原版本
cp ~/.claude/skills/writing-coach/skill.md ~/.claude/skills/writing-coach/skill.md.backup

# 使用 v2 版本
cp /Users/add/.claude/skills/writing-coach-v2/SKILL.md ~/.claude/skills/writing-coach/skill.md
```

### 并排测试

```bash
# 重命名为独立 skill
mv /Users/add/.claude/skills/writing-coach-v2 ~/.claude/skills/writing-coach-v2
```

## 📚 文档说明

- **SUMMARY.md**：快速使用说明与对比
- **COMPARISON.md**：v1 vs v2 详细对比
- **REPORT.md**：yao-meta-skill 方法论应用
- **references/hkr_r_guide.md**：HKR+R 完整指南
- **references/analogy_system.md**：类比创作指南

## 🤝 贡献者

- **Original Skill**：基于 original writing-coach
- **Methodology**：yao-meta-skill v2.0
- **Author**：Claude Sonnet 4.5

## 📄 许可证

MIT License

## 🔗 相关链接

- [原版 writing-coach](https://github.com/hongxiaojun/writing-coach)
- [yao-meta-skill](https://github.com/hongxiaojun/ljg-skills/tree/master/skills/yao-meta-skill)

---

**版本**：2.0.0
**更新日期**：2024-03-31
**仓库**：https://github.com/hongxiaojun/writing-coach-v2
