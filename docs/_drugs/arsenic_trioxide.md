---
layout: default
title: Arsenic Trioxide
parent: 僅模型預測 (L5)
nav_order: 72
evidence_level: L5
indication_count: 10
monitor_inn: "ARSENIC TRIOXIDE"
predicted_indications: ["unclassified myelodysplastic syndrome", "refractory cytopenia of childhood", "severe congenital hypochromic anemia with ringed sideroblasts", "aregenerative anemia", "partial deletion of the long arm of chromosome 5", "myelodysplastic syndrome", "Ewing sarcoma", "dermatofibrosarcoma protuberans", "liposarcoma", "ovarian myxoid liposarcoma"]
last_modified_at: 2026-11-24
description: "Arsenic Trioxide：預測新適應症為未分類骨髓增生異常症候群 (unclassified myelodysplastic syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Arsenic Trioxide
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## 三氧化二砷 (Arsenic Trioxide)：抗腫瘤細胞毒性藥物（誘導凋亡與分化） → 未分類骨髓增生異常症候群 (unclassified myelodysplastic syndrome)
{: .text-alpha }

## 一句話總結

三氧化二砷是一種抗腫瘤藥物，透過誘導癌細胞凋亡與分化發揮作用。
TxGNN 模型預測它可能對**未分類骨髓增生異常症候群 (unclassified myelodysplastic syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**直接研究這個特定疾病，僅有模型預測支持。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 未分類骨髓增生異常症候群 (unclassified myelodysplastic syndrome) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Arsenic Trioxide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「TRISENOX 的作用機轉尚未完全明瞭。在體外試驗中，三氧化二砷可使 NB4 人類前骨髓細胞白血病細胞出現具細胞凋亡特徵的形態變化及 DNA 片段化。三氧化二砷亦會造成融合蛋白前骨髓細胞白血病（PML）-視網酸受體（RAR）-alpha 的損傷或降解。」英文原文："The mechanism of action of TRISENOX is not completely understood. Arsenic trioxide causes morphological changes and DNA fragmentation characteristic of apoptosis in NB4 human promyelocytic leukemia cells in vitro. Arsenic trioxide also causes damage or degradation of the fusion protein promyelocytic leukemia (PML)-retinoic acid receptor (RAR)-alpha."（[DailyMed: Trisenox (arsenic trioxide) prescribing information, Cephalon, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=101fc347-d0ad-4aee-8b06-9feb187fd741)，版本日期 2022-06-30；查閱日期 2026-11-19）。根據已知資訊，三氧化二砷在血液惡性腫瘤中具有活性，文獻描述的作用包括誘導凋亡、調節 NF-κB/FLIP 路徑與促進分化。

未分類骨髓增生異常症候群屬於更廣泛的 MDS 範疇。三氧化二砷在 MDS 整體族群中已有多項臨床研究，因此模型給出的高分很可能來自 MDS 類別的相似性。

需要強調的是，沒有任何研究直接針對「未分類 MDS」這個細分類型，因此這個預測目前僅是模型推論，並非實證結果。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59724 | ARSENOL ORAL SOLUTION 1MG/ML | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性抗腫瘤藥物（含砷化合物） |
| 骨髓抑制風險 | 請參考原廠仿單 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 血液學參數（CBC）、肝腎功能、電解質（鉀、鎂）、心電圖（QT 間期） |
| 處置防護 | 建議依細胞毒性藥物處置規範操作 |

請參考原廠仿單的警語與注意事項。

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，以下為部分主要項目：
  - 嚴重等級（Major）：Hydrocortisone、Amphotericin B（含脂質複合物、膽固醇硫酸酯及脂質體劑型）、Cisapride、Clarithromycin、Dolasetron、Granisetron、Levofloxacin
  - 中度等級（Moderate）：Famotidine、Loperamide、Bisacodyl、Castor oil、Glycerin、Lactitol、Lactulose、Magnesium citrate、Magnesium hydroxide
  - 輕微等級（Minor）：Metronidazole
  - 其中多個嚴重等級藥物與 QT 間期延長或電解質失衡有關，使用時需特別留意。

## 結論與下一步

**決策：Hold**

**理由：**
針對未分類骨髓增生異常症候群，目前沒有任何直接的臨床試驗或文獻，證據等級僅為 L5，高分來自 MDS 類別的相似性推論。

**若要推進需要：**
- 確認該細分類型是否有足夠的病例族群，並釐清它與一般 MDS 研究族群的關係
- 補充詳細的作用機轉資料
- 取得原廠仿單中的警語與禁忌症，特別是 QT 延長與心臟相關風險
- 可先參考一般 MDS 的臨床試驗（例如 Phase 1/2 組合療法研究）設計針對此亞型的探索性研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Trisenox (arsenic trioxide) prescribing information, Cephalon, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=101fc347-d0ad-4aee-8b06-9feb187fd741) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

