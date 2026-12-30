# Changelog

## [v0.2.0] - 2026-12-30

**Type: update**

The complete AMR50 without the upper cabinet is now called all instead of base. The model itself is the same.

- **Version:** 0.1.0 → 0.2.0 (MINOR, breaking). `variant:=base` is now `variant:=all`; `amr50_base` file names and the robot name are now `amr50_all`. TF frame names are unchanged.
- **Naming:** base is only the motor and CCU layer (no model here), all is the complete chassis with its sensors, nurse is all plus the upper cabinet.
- **Checked on a PC:** the expanded all model equals the old base model, and nurse is unchanged. **Not run on a robot:** this release.

**類型：更新**

沒有上層櫃體的完整 AMR50，名稱從 base 改成 all。模型本身沒有改變。

- **版號：**0.1.0 → 0.2.0（MINOR，不相容）。`variant:=base` 改成 `variant:=all`；`amr50_base` 的檔名和模型名稱改成 `amr50_all`。TF 座標名稱不變。
- **命名：**base 只有馬達和 CCU 層（這裡沒有它的模型），all 是含感測器的完整底盤，nurse 是 all 加上上層櫃體。
- **在電腦上檢查：**展開後的 all 模型和舊的 base 相同，nurse 沒有改變。**尚未上車執行：**這一版。

## [v0.1.0] - 2026-12-30

First public release. 首次公開。
