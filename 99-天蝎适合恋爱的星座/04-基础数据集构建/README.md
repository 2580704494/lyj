# 04 基础数据集构建

[12 组合覆盖清单](12组合覆盖清单.csv)每行代表一个“天蝎为第一方、另一太阳星座为第二方”的候选记录。`initial_checked` 只表示页面和分数经桌面初核；仍需按统一流程复核并归档。其余十项为 `not_collected`，空分值不是 0。

正式原子表需含 `pair_id, sign_a, sign_b, source_id, score_value, score_max, source_url, access_date, availability, review_status`；文字主题另建编码表，一行一个主题。若需要检查反向顺序，另建反向记录，不覆盖天蝎为第一方的原始数据。

完整核验后才能计算各分值档的数量或按分值排序；图面只应称“来源评价高低”，不称现实关系适配度。抽样不完整时展示已核部分与缺失标记。
