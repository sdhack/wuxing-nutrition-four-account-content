# 维护说明

当前版本：`V1.11.0`。

每次更新 `SKILL.md`、参考资料、脚本或 UI 元数据时，都必须递增版本、更新 `agents/openai.yaml` 的 `display_name`，并在 `CHANGELOG.md` 记录变更。展示名固定为 `GM 四账号内容创作 V版本号`。

提交前检查四账号人设、健康主张边界、跨平台差异化和对 `master-copywriting` 的依赖规则。

所有文本文件以 UTF-8（无 BOM）保存；Windows 上的 Python 校验必须启用 UTF-8 模式，避免系统默认 GBK 造成误判。
