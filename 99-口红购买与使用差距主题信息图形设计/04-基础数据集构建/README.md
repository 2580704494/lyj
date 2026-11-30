# 04 基础数据集构建

基本规则：一行代表一个观察对象，一列代表一个变量，一个单元格只放一个值。不能在“色系”一格写“豆沙、正红”；多值使用多列或关联表。ID 用于关联，不参与平均数计算。

受访者表：respondent_id（匿名标识）、owned_count（拥有支数，整数）、used_30d_count（近 30 天使用过的支数，整数）。

口红表：respondent_id、lipstick_id、product_type（类别）、color_family（色系）、texture（质地）、purchase_date（日期或缺失）、last_used_date（日期或缺失）、used_30d（是/否/未知）、purchase_reason_code（单一主因）、nonuse_reason_code（单一主因或不适用）。原因若允许多选，另建 lip_reason 表：lipstick_id、reason_type、reason_code，每个原因一行。

图像另存独立文件，用 image_path 列保存一个路径；开放文字单独放 note_text，不混入数字字段。空缺写空值，未知与“不适用”分开编码。建议先制作字段字典，再录入真实数据；不要编造样本。
