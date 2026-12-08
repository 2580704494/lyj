# 05 叙事框架搭建

主问题：样本中买下的唇部彩妆，最近 30 天有多少至少使用过一次？

1. respondent_id + owned_count：呈现各人拥有量的分布。
2. respondent_id + owned_count + used_30d_count：计算每人差值 owned_count - used_30d_count；比较拥有与近期使用，而非直接称为浪费。
3. lipstick_id + used_30d + color_family：比较近期使用与未使用口红的色系分布；图中标注分母。
4. lipstick_id + purchase_reason_code + nonuse_reason_code：对照购买动机与未用原因；仅在同一支有两项记录时做配对。
5. respondent_id + lipstick_id + 个别文字记录/授权照片：选择一位案例讲述具体选择过程，不代替总体结论。

叙事顺序：开场拥有量 → 核心差距 → 色系与原因 → 个人案例 → 带样本范围的结论。
