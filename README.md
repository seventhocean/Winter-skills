# Winter Skills

Winter 的公开 Agent Skills 集合，提供可直接安装、复用和更新的 AI Agent 工作能力。

## Skills

| Skill | 用途 |
|---|---|
| `winter-skill-manager` | 盘点、分类和维护本地 Agent Skills、软链接与项目级引用，支持安全审计、断链清理、可恢复下线/隔离、迁移、验证和回滚。 |
| `winter-grok-connect` | 基于官方 Grok Build CLI 的只读第二意见、方案评审、反方挑战与可验证原生 X 搜索（需 Node.js 18+ 及 `grok login`，内置运行时改编自 `yichen-grok-consult`，遵循其个人/非商用条款）。 |

## 安装

使用通用的 [`skills` CLI](https://www.skills.sh/docs/cli) 安装，无需手动克隆仓库。

```bash
npx -y skills add seventhocean/Winter-skills \
  --skill winter-skill-manager \
  --agent claude-code \
  --global
```

将 `--agent claude-code` 替换为目标 Agent，也可以重复指定多个 Agent；去掉 `--global` 可安装到当前项目。

## 更新

```bash
npx skills update winter-skill-manager --global
```

## 使用

安装完成后，直接用自然语言描述任务即可。需要整理本地 Skill、巡检断链、安全审计或清理下线 Skill 时，Agent 会自动调用 `winter-skill-manager`。

## 许可说明

当前仓库尚未声明统一的开源许可证；在补充正式许可证前，请勿推定额外授权。
