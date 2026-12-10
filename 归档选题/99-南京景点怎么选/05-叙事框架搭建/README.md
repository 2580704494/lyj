# 05 叙事框架搭建（待真实数据）

阅读路径：提出旅行需求 → 查找相符体验 → 查看景点位置与分项条件 → 比较候选并自行选择。每条“适合某需求”的命题需指向该需求定义、景点证据和适用条件；缺少证据时只能写“待核”。

主要字段关系：`need_id + site_id + evidence_source_id` 支撑条件性匹配；`site_id + parent_site_id` 说明景区包含；`site_id + entry_location + travel_mode` 在坐标与路线核实后才支持可达性判断；`site_id + valid_date + cost/booking/opening` 支持有时效的门槛说明。

不使用“全市最佳”“性价比第一”或统一总分作结论。后续按[09 视觉叙事](../../../09-视觉叙事与隐喻架构/README.md)建立命题证据表。
