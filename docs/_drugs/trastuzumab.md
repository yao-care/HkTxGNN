---
layout: default
title: Trastuzumab
parent: 僅模型預測 (L5)
nav_order: 896
evidence_level: L5
indication_count: 6
monitor_inn: "TRASTUZUMAB"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
last_modified_at: 2026-12-02
description: "Trastuzumab：預測新適應症為惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor)（證據等級 L5）。香港藥劑製品註冊：15 張（有效 13 張）"
---

# Trastuzumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Trastuzumab: 惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor)
{: .text-alpha }

## 一句話總結

Trastuzumab 是一種針對 HER2 的藥物，在知識圖譜中記錄的原適應症為 HER2 陽性乳癌。
TxGNN 模型預測它可能對**惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor) |
| TxGNN 預測分數 | 0.9948 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 13 張／共 15 張） |
| 許可證數 | 15 張（有效 13 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Trastuzumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「HER2（或 c-erbB2）原致癌基因編碼一種 185 kDa 之跨膜受體蛋白，其結構與表皮生長因子受體相關。Trastuzumab 產品已於體外試驗及動物中證實可抑制過度表現 HER2 之人類腫瘤細胞增生。」英文原文："The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2."（[DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c)，版本日期 2026-06-26；查閱日期 2026-11-19）。根據已知資訊，Trastuzumab 是靶向 HER2（ERBB2）的單株抗體，在 HER2 陽性乳癌中的角色已被知識圖譜記錄，但尚無資料說明它如何作用於這個新適應症。

惡性皮膚顆粒細胞瘤是罕見腫瘤，目前沒有已確立的 HER2 依賴性。這個預測僅來自 TxGNN 的高分（0.9948），沒有任何臨床或文獻資料佐證。若要建立合理的機轉依據，必須先確認該腫瘤是否有 HER2 表現或擴增。

其他排名較前的預測（如 ectomesenchymoma、HHV-8 相關腫瘤、中耳神經內分泌腫瘤）同樣缺乏 HER2 相關證據。排名較後的泌尿上皮癌（腎盂肉瘤樣移行細胞癌、前列腺尿道泌尿上皮癌）因部分泌尿上皮癌有 HER2 過度表現，生物學上相對較有討論空間，但目前同樣沒有試驗或文獻支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

以下列出 5 張主要許可證，其核准適應症文字在資料中未提供：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64165 | HERCEPTIN SOLUTION FOR INJECTION 600MG/5ML (FOR SUBCUTANEOUS USE ONLY) | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-50618 | HERCEPTIN POWDER FOR INJ 150MG | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-67312 | TRAZIMERA POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 150MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 已註銷 |
| HK-66513 | HERZUMA POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 150MG | 單一成分 | CELLTRION HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-66599 | KANJINTI POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 150MG | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 15 張）。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（抗 HER2 單株抗體） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：資料共收錄 94 筆交互作用。其中列為嚴重（Major）的包括 Deferiprone、Samarium (153Sm) lexidronam、Adalimumab、Baricitinib；列為中度（Moderate）的包括 Warfarin、Dicoumarol、Paclitaxel、Zidovudine、Azathioprine、Alemtuzumab 等。以上僅為部分清單。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數支持，沒有任何直接研究該疾病的臨床試驗或文獻，證據等級為 L5。
- 惡性皮膚顆粒細胞瘤沒有已知的 HER2 依賴性，機轉依據不足。

**若要推進需要：**
- 檢測該腫瘤檢體的 HER2 表現或擴增狀態
- 針對此疾病與 HER2 靶向治療進行系統性文獻與試驗檢索
- 取得 Trastuzumab 的作用機轉資料與完整原廠仿單（警語、禁忌症）
- 若 HER2 證據不足，可改為優先評估泌尿上皮癌類（如腎盂肉瘤樣移行細胞癌、前列腺尿道泌尿上皮癌）作為較合理的研究問題

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

