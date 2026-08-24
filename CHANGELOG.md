# Changelog

本文件记录 `wuxing-nutrition-four-account-content` 的可见行为和配套文件变化。

## [Unreleased]

- 后续变更记录于此区块，发布新版本时移入对应版本号。

## [1.3.4] - 2026-08-24

### Changed

- README 增加六图尺寸逻辑、Nano Banana Pro 执行流程、提示词模板和生图后验收清单。
- 明确区分 3:4 总图、2×3 均分格子和每格 9:16 内容安全区，减少比例误用和裁切歧义。

## [1.3.3] - 2026-08-24

### Changed

- 明确六图总图使用 3:4、2 行 × 3 列均分布局。
- 每格增加居中的 9:16 内容安全区，人物主体、文字和关键道具严格限制在安全区内。
- 允许安全区外使用连续场景背景补位，避免白边，同时保持 9:16 主体内容可按规则提取。

## [1.3.2] - 2026-08-24

### Changed

- 优化六图生图提示词：取消白边、外边距、圆角、阴影和装饰性留白。
- 将六图总图改为 2×3 等分拼图，整体比例 1:2，每格最终裁剪为 3:4，解决原有总图比例与单格比例不一致的问题。
- 增加极细深色裁剪分隔线、固定六格顺序和安全区规则，支持精准裁剪六张独立图片。

## [1.3.1] - 2026-08-24

### Changed

- 将抖音六图外部封面和六图总图的整体生图比例从 1:1 更新为 3:4。
- 保持六图内部 2×3 组织方式及每个竖版宫格 9:16 比例不变。

## [1.3.0] - 2026-08-24

### Added

- 增加互动优先硬门：成稿必须同时具备停留理由、完播结构、点赞价值、评论分歧和关注理由。
- 增加口播、六图和长内容的差异化互动结构要求。
- 增加发布后按停留、完播、点赞、评论、收藏分享和关注转化分层复盘的规则。
- 增加中年人物视觉年龄锚点，降低生图模型把周叔和兰姐生成得过老的风险。

### Changed

- 四个账号建议年龄统一下调 5 岁：阿凯 23-27 岁、周叔 37-43 岁、满满 21-25 岁、兰姐 37-43 岁。
- README 和包结构校验与当前文件结构同步。

## [1.2.0] - 2026-08-22

### Added

- 增加动态场景生成规则、四账号场景差异化和连续场景约束。

## [1.1.0] - 2026-08-22

### Added

- 增加四账号差异化内容支柱、真人生活化表达和批次终检规则。
- 增加抖音六图图文的连续场景、生图提示词和平台输出约束。

[Unreleased]: https://github.com/sdhack/wuxing-nutrition-four-account-content/compare/v1.3.1...HEAD
[1.3.1]: https://github.com/sdhack/wuxing-nutrition-four-account-content/compare/v1.3.0...v1.3.1
[1.3.0]: https://github.com/sdhack/wuxing-nutrition-four-account-content/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/sdhack/wuxing-nutrition-four-account-content/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/sdhack/wuxing-nutrition-four-account-content/releases/tag/v1.1.0
