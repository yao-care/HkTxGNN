---
layout: default
title: Tipiracil
parent: 僅模型預測 (L5)
nav_order: 882
evidence_level: L5
indication_count: 9
monitor_inn: "TIPIRACIL"
predicted_indications: ["cecum villous adenoma", "lipoma of colon", "cecum neuroendocrine tumor G1", "colonic lymphangioma", "cecal disease", "colon leiomyoma", "benign neoplasm of cecum", "cavernous hemangioma of colon", "colorectal gastrointestinal stromal tumor"]
last_modified_at: 2026-11-24
description: "Tipiracil：預測新適應症為盲腸絨毛狀腺瘤 (cecum villous adenoma)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Tipiracil
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
{: .fs-6 .fw-300 }

---

## 目錄
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 藥師評估報告

</div>

## Tipiracil: 盲腸絨毛狀腺瘤 (cecum villous adenoma)
{: .text-alpha }

## 一句話總結

Tipiracil 是胸苷磷酸化酶抑制劑，與 trifluridine 組成複方（Lonsurf）使用。
TxGNN 模型預測它可能對**盲腸絨毛狀腺瘤 (cecum villous adenoma)** 有效，
但目前**沒有任何臨床試驗或直接相關文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 盲腸絨毛狀腺瘤 (cecum villous adenoma) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 trifluridine and tipiracil（含 Tipiracil 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「LONSURF 由胸苷類核苷類似物 trifluridine 及胸苷磷酸化酶抑制劑 tipiracil 以莫耳比 1:0.5（重量比 1:0.471）組成。加入 tipiracil 可藉由抑制胸苷磷酸化酶對 trifluridine 之代謝，而增加 trifluridine 暴露量。」英文原文："LONSURF consists of a thymidine-based nucleoside analog, trifluridine, and the thymidine phosphorylase inhibitor, tipiracil, at a molar ratio 1:0.5 (weight ratio, 1:0.471). Inclusion of tipiracil increases trifluridine exposure by inhibiting its metabolism by thymidine phosphorylase."（[DailyMed: Lonsurf (trifluridine and tipiracil) prescribing information, Taiho Pharmaceutical Co., Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f5beed22-d71d-4c0d-8dca-2c7317d65d85)，版本日期 2025-11-05；查閱日期 2026-11-19）。根據已知資訊，tipiracil 是胸苷磷酸化酶抑制劑，在複方中的作用是抑制 trifluridine 被快速分解，以提高其血中濃度。

預測的疾病為良性結腸腺瘤，與藥物目前使用的部位同為大腸，因此模型可能是由組織位置的相近性推得此關聯。然而，目前沒有機轉或臨床證據顯示，細胞毒性治療適合用於良性病灶。

整體而言，這項預測的合理性僅建立在解剖部位的相近上，生物學上的支持薄弱，需視為假說而非可行動的結論。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65361 | LONSURF TABLETS 20MG/8.19MG | 複方 | DKSH HONG KONG LIMITED | 有效 |
| HK-65360 | LONSURF TABLETS 15MG/6.14MG | 複方 | DKSH HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（核苷類似物複方的組成之一，tipiracil 本身為胸苷磷酸化酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項（複方使用時，文獻報告有白血球減少、嗜中性白血球減少） |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 建議監測 CBC（含分類）、肝腎功能 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：資料共 14 筆，其中 13 筆為中度等級，主要包括 cimetidine、tafenoquine、ketoconazole、brigatinib、crizotinib、encorafenib、ethinylestradiol、lenvatinib、medroxyprogesterone acetate、megestrol acetate、ribociclib、rucaparib、vandetanib。另有 1 筆為藥理資料庫記錄的 tipiracil 與冠狀病毒非結構蛋白 15 的結合關聯，未標示嚴重度。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
本預測僅有模型分數，沒有臨床試驗或直接研究支持；對於良性病灶，使用具骨髓抑制風險的細胞毒性治療，缺乏生物學依據，風險明顯大於可預期的益處。

**若要推進需要：**
- 取得 tipiracil 詳細的作用機轉資料
- 取得香港仿單的警語與禁忌症
- 找到直接研究此疾病的臨床或前臨床證據
- 釐清良性腺瘤使用此藥是否有任何合理的治療情境，並與現行內視鏡切除等標準處置比較

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lonsurf (trifluridine and tipiracil) prescribing information, Taiho Pharmaceutical Co., Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f5beed22-d71d-4c0d-8dca-2c7317d65d85) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

