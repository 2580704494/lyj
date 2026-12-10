# 05 叙事框架搭建｜从列组合到命题

第一版叙事主线暂定：**明代可见的南京制扇匠人和扇骨工艺 → 清代地方作坊、材料与商号线索 → 近现代工厂转型（待原始档案） → 2009 年列入省级非遗及当代传承**。此顺序只连接已知节点，不暗示中间年代的连续发展或单调兴衰。

| 列组合 | 可以形成的信息 | 证据门槛 |
|---|---|---|
| `period_label + claim_text + source_id + verification_status` | 有出处且标强弱的时间节点 | 不能把整理文章写成原始档案 |
| `object_id + period_label + material/shape + holding_institution` | 分期实物的形态对照 | 每件实物有藏品号、年代和金陵归属依据 |
| `period_label + use_category + evidence_source_id` | 某时期有记录的使用方式 | 有直接文本或实物；并存用途不写成替代 |
| `year_value + institution_id + change_type + source_id` | 工厂、研究所或非遗保护节点 | 精确年份需原始公告或档案复核 |

目前[历史主张证据表](../04-基础数据集构建/历史主张证据表.csv)可支撑**有条件的文字时间线**；[实物线索](../04-基础数据集构建/实物线索.csv)尚不能支撑逐朝实物演变图。下一轮用[09 视觉叙事](../../09-视觉叙事与隐喻架构/README.md)给每一条拟写的画面结论建立 `claim_id → source_id → visual_id` 关系。
