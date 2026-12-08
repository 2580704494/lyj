# 04 基础数据集构建

## 原子表设计
**每行 = 一家来源对一个有方向星座组合的一次配对评价；每列 = 一个字段；每格 = 一个值。**组合 ID 仅是记录键，不把“星座A+星座B”挤进同一单元格。

建议基础表字段：pair_record_id、sign_a、sign_b、source_id、score_value（整数）、score_max（整数）、source_url（一个 URL）、access_date（ISO 日期）、availability（present/missing/unknown）。星座名称是名义数据；分值是量化数据；解释可另存 note_text（一个单独文本字段）；图片本体另存，image_path 只保存一个相对路径。一个格子中不能塞“白羊座/金牛座”“4/10”“互补、冲突”之类的组合值。

**多个关键词**进入单独的 pair_keyword.csv：pair_record_id、keyword_code，一行一个词。**来源表**另存：source_id、publisher、url、rights_note。读者测试也用独立表，不能与网站评分合并。

## 真实示例与缺失
见 [已核实示例.csv](已核实示例.csv)：仅 2 条，不能据此计算十二星座排行、等级分布或完整热力图。4/10、8/10 已拆分为 score_value 与 score_max 两列。未采集的 142 个有方向格子不是 0 分；应继续采集或在最终图中标缺失。

## 派生表
只有完成来源覆盖核查后才制作派生统计表：可按星座求已覆盖组合的分数分布、按分数段计数。必须写清分母、缺失项和公式；不可用局部样本冒充全部组合。只有逐一确认反向评分一致后，才允许由 144 条有方向记录推导 78 种无方向组合。

## 校验
检查 record_id 唯一、星座名称属于 12 类、score_value 在 0..score_max 内、source_url 非空、日期格式统一；正反组合是否同分需报告，不自动镜像。