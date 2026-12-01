---
layout: default
title: Mercaptopurine
parent: 中證據等級 (L3-L4)
nav_order: 565
evidence_level: L3
indication_count: 8
monitor_inn: "MERCAPTOPURINE"
predicted_indications: ["myeloid leukemia", "pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "pulmonary blastoma", "Hodgkins lymphoma", "primary pulmonary lymphoma", "small cell lung carcinoma", "well-differentiated fetal adenocarcinoma of the lung"]
last_modified_at: 2026-11-24
description: "Mercaptopurine：預測新適應症為骨髓性白血病 (myeloid leukemia)（證據等級 L3）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Mercaptopurine
{: .fs-9 }

證據等級: **L3** | 預測適應症: **8** 個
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

## Mercaptopurine: 骨髓性白血病 (myeloid leukemia)
{: .text-alpha }

## 一句話總結

Mercaptopurine 是一種嘌呤類抗代謝藥物，屬於細胞毒性化療藥。
TxGNN 模型預測它可能對**骨髓性白血病 (myeloid leukemia)** 有效，
目前有 **15 個臨床試驗**和 **20 篇文獻**與此方向相關，但直接以 mercaptopurine 本身驗證的證據有限，證據等級為 **L3**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 骨髓性白血病 (myeloid leukemia) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L3 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

Mercaptopurine 是嘌呤類似物，其代謝產物硫鳥嘌呤核苷酸會嵌入 DNA/RNA，並抑制嘌呤的從頭合成，對快速分裂的白血病細胞具有細胞毒性。這種機轉並不限於淋巴性白血病，在骨髓性白血病上同樣有理論基礎。根據美國 FDA 核准的 Mercaptopurine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Mercaptopurine是一種嘌呤類似物，經細胞內運輸及活化後形成包括thioguanine核苷酸（TGNs）在內的代謝物。TGNs併入DNA或RNA會導致細胞週期停滯及細胞死亡。」英文原文："Mercaptopurine is a purine analog that undergoes intracellular transport and activation to form metabolites including thioguanine nucleotides (TGNs). Incorporation of TGNs into DNA or RNA results in cell-cycle arrest and cell death."（[DailyMed: mercaptopurine prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a366cf3-91f0-4aa4-8f34-a7a27cad8f15)，版本日期 2026-07-22；查閱日期 2026-11-19）。）

在臨床實務上，口服 mercaptopurine 合併 methotrexate 已被用於急性前骨髓細胞白血病 (APL) 的維持治療，兒童急性骨髓性白血病也有人嘗試類 ALL 的鞏固治療。因此骨髓性白血病的連結，部分是由已知用途延伸而來。

不過，對於非 APL 的急性骨髓性白血病，證據仍不夠確立。現有支持主要是一項口服 6-MP 加 methotrexate 維持治療的世代研究，以及一項老年 AML 的 6-MP 低劑量持續給藥前瞻性先導研究，兩者規模都小，且沒有隨機對照試驗單獨檢驗 mercaptopurine 的效果。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02521493](https://clinicaltrials.gov/study/NCT02521493) | Phase 3 | 進行中（不再招募） | 280 | 唐氏症兒童 AML 的風險分層、依反應調整化療；6-MP 的貢獻無法單獨判斷 |
| [NCT06199557](https://clinicaltrials.gov/study/NCT06199557) | Phase 1/2 | 招募中 | 48 | 6-MP 或 hydroxyurea 合併 valproic acid，用於不適合標準治療的 AML／高風險 MDS |
| [NCT05506332](https://clinicaltrials.gov/study/NCT05506332) | Phase 1 | 招募中 | 10 | Venetoclax 合併 6-MP 用於復發／難治性 AML，規模很小 |
| [NCT00492856](https://clinicaltrials.gov/study/NCT00492856) | Phase 3 | 完成 | 105 | APL 維持治療對比觀察；6-MP 效果與其他藥物混雜 |
| [NCT00002701](https://clinicaltrials.gov/study/NCT00002701) | Phase 3 | 未知 | 750 | ATRA 合併 idarubicin 的 APL 方案，維持治療歷來含 6-MP 與 methotrexate |
| [NCT00003934](https://clinicaltrials.gov/study/NCT00003934) | Phase 3 | 完成 | 420 | APL 維持治療比較間歇性 tretinoin 與 tretinoin 加 mercaptopurine 和 methotrexate |
| [NCT00136084](https://clinicaltrials.gov/study/NCT00136084) | Phase 3 | 完成 | 238 | 新診斷 AML／骨髓增生異常的合作試驗，比較不同劑量 cytarabine |
| [NCT00047268](https://clinicaltrials.gov/study/NCT00047268) | Phase 3 | 未知 | 未提供 | 兒童骨髓增生異常症候群的診斷與治療研究 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [26425037](https://pubmed.ncbi.nlm.nih.gov/26425037/) | 2015 | 世代研究 | Journal of Korean Medical Science | 不適合移植的 AML 患者接受口服 6-MP 加 methotrexate 維持治療，評估無白血病存活與整體存活 |
| [27275453](https://pubmed.ncbi.nlm.nih.gov/27275453/) | 2016 | 前瞻性先導研究 | South Asian Journal of Cancer | 老年 AML 使用口服 6-MP 低劑量持續給藥 |
| [38828002](https://pubmed.ncbi.nlm.nih.gov/38828002/) | 2024 | 世代研究 | Therapeutic Advances in Hematology | 兒童 AML 使用雙誘導與類 ALL 鞏固的強化化療 |
| [32459546](https://pubmed.ncbi.nlm.nih.gov/32459546/) | 2020 | 回顧性研究 | Pediatric Hematology and Oncology | 幼年型骨髓單核球白血病在 cytarabine 與 6-MP 序列治療後的結果 |
| [3513537](https://pubmed.ncbi.nlm.nih.gov/3513537/) | 1986 | 臨床研究 | American Journal of Clinical Oncology | Hydroxyurea 與 6-MP 用於慢性顆粒球性白血病 |
| [33183436](https://pubmed.ncbi.nlm.nih.gov/33183436/) | 2021 | 回顧 | Journal of Nanoscience and Nanotechnology | 6-MP 奈米藥物在白血病治療的應用 |
| [2676034](https://pubmed.ncbi.nlm.nih.gov/2676034/) | 1989 | 回顧 | Blood Reviews | 嘌呤代謝作為白血病化療的標的 |
| [34442422](https://pubmed.ncbi.nlm.nih.gov/34442422/) | 2021 | 回顧 | Journal of Personalized Medicine | NUDT15 基因多型與硫嘌呤類藥物的嚴重不良反應 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-03770 | PURI-NETHOL TAB | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-65479 | ALLMERCAP MERCAPTOPURINE ORAL SUSPENSION 20MG/ML | 單一成分 | LINK HEALTHCARE HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（嘌呤類抗代謝藥） |
| 骨髓抑制風險 | 高（可能出現白血球、嗜中性球、血小板減少及貧血；NUDT15／TPMT 基因多型者風險更高） |
| 致吐性分級 | 低 |
| 監測項目 | CBC（含分類）、肝功能、腎功能、膽紅素 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

## 安全性考量

- **需特別留意的疾病狀態**：資料顯示在下列情況需謹慎或列為禁忌考量：腎臟疾病、肝臟疾病、膽囊疾病、胰臟炎、膽汁鬱積、高膽紅素血症（含 Gilbert 症候群）、血小板減少、嗜中性球減少、白血球減少、顆粒球缺乏症、貧血、肝脾 T 細胞淋巴瘤。這些項目並非來自仿單原文，使用前請核對原廠仿單。
- **藥物交互作用**：已查得 100 筆，主要中度交互作用包括 mesalazine、balsalazide、olsalazine、sulfasalazine（5-ASA 類）及 naltrexone；levofloxacin 為輕度。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
Mercaptopurine 的抗白血病機轉合理，且在 APL 維持治療及部分 AML 研究中有使用紀錄，另有小型世代與先導研究支持。但沒有隨機試驗單獨驗證 mercaptopurine 本身，對非 APL 的 AML 證據偏弱，且骨髓抑制風險高，適合在嚴格控管下進一步研究。

**若要推進需要：**
- 設計或取得以 mercaptopurine 為單一變項的對照研究（尤其是非 APL 的 AML 維持治療）
- 補齊詳細的作用機轉資料與原廠仿單的警語、禁忌
- 建立 TPMT／NUDT15 基因型檢測與血液學監測計畫
- 確認香港核准適應症文字，以評估是否屬於適應症外使用

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: mercaptopurine prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a366cf3-91f0-4aa4-8f34-a7a27cad8f15) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

