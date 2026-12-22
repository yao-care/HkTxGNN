---
layout: default
title: Fludarabine Phosphate
parent: 僅模型預測 (L5)
nav_order: 454
evidence_level: L5
indication_count: 10
drugbank_id: DB01073
monitor_inn: "Fludarabine"
predicted_indications: ["plasma cell myeloma", "hyperthyroidism", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "indolent plasma cell myeloma", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "brain small vessel disease 1 with or without ocular anomalies", "myelodysplastic syndrome", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "diabetic nephropathy"]
last_modified_at: 2026-12-22
description: "Fludarabine Phosphate：預測新適應症為漿細胞骨髓瘤 (plasma cell myeloma)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Fludarabine Phosphate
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

## Fludarabine Phosphate: 漿細胞骨髓瘤 (plasma cell myeloma)
{: .text-alpha }

## 一句話總結

Fludarabine Phosphate 是一種嘌呤類似物，可造成深度淋巴細胞清除。
TxGNN 模型預測它可能對**漿細胞骨髓瘤 (plasma cell myeloma)** 有效，
目前有 **35 個相關臨床試驗**和 **20 篇文獻**，但多數是移植處置或細胞治療中的間接角色，並非單藥抗骨髓瘤證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 漿細胞骨髓瘤 (plasma cell myeloma) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

證據等級說明：所列試驗與文獻中，沒有任何一項是以 fludarabine 本身作為變數、直接研究骨髓瘤療效。試驗多為移植處置或 CAR-T 淋巴清除的背景用藥，因此依規則評為 L5，並建議暫緩（Hold），僅可在嚴格限定的移植或細胞治療方案內討論。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fludarabine Phosphate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fludarabine phosphate 會迅速轉換為具活性的 2-fluoro-ara-ATP，其似乎經由抑制 DNA 聚合酶 α、核糖核苷酸還原酶及 DNA 引子酶而抑制 DNA 合成。」英文原文："Fludarabine phosphate is rapidly converted to active 2-fluoro-ara-ATP, which appears to inhibit DNA synthesis through inhibition of DNA polymerase alpha, ribonucleotide reductase and DNA primase."（[DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951)，版本日期 2026-09-20；查閱日期 2026-12-22）。根據已知資訊，Fludarabine 是嘌呤類似物，能造成深度淋巴細胞清除與免疫抑制。在骨髓瘤治療中，它常作為異體造血幹細胞移植前降低強度處置（reduced-intensity conditioning）的成分，以及 BCMA 導向 CAR-T 治療前的淋巴清除骨幹（通常與 cyclophosphamide 併用）。

因此，這項預測反映的是它在骨髓瘤治療流程中的「支持與處置」角色，而非獨立的抗骨髓瘤藥物。TxGNN 的高分（0.9982）與此一致，但它代表網絡鄰近性，並非臨床療效證明。

## 臨床試驗證據

資料中共有 35 項相關試驗，以下列出最相關的 10 項。這些試驗多數為小型、提前終止，或 fludarabine 只是處置方案的一部分。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00134004](https://clinicaltrials.gov/study/NCT00134004) | Phase 2 | 完成 | 210 | 含 fludarabine 與 cyclophosphamide 的非清髓處置，用於血液惡性腫瘤的部分 HLA 不合骨髓移植；未單獨分析骨髓瘤 |
| [NCT00028600](https://clinicaltrials.gov/study/NCT00028600) | Phase 2 | 完成 | 60 | 自體移植後接非清髓異體移植，用於多發性骨髓瘤 |
| [NCT03128359](https://clinicaltrials.gov/study/NCT03128359) | Phase 2 | 完成 | 38 | 移植後 cyclophosphamide 預防 GVHD；研究變數並非 fludarabine |
| [NCT04674813](https://clinicaltrials.gov/study/NCT04674813) | Phase 1 | 完成 | 130 | CC-95266（BCMA 導向細胞治療）用於復發/難治型骨髓瘤；fludarabine 用於淋巴清除，屬間接角色 |
| [NCT01163357](https://clinicaltrials.gov/study/NCT01163357) | Phase 1 | 完成 | 18 | Bortezomib 加 fludarabine/melphalan 作為高風險骨髓瘤異體移植前處置 |
| [NCT00856388](https://clinicaltrials.gov/study/NCT00856388) | NA | 完成 | 62 | Fludarabine、melphalan 與低劑量全身照射的降低強度異體移植 |
| [NCT03706547](https://clinicaltrials.gov/study/NCT03706547) | Phase 1 | 未知 | 20 | 抗 CD19/BCMA 雙特異性 CAR-T 用於復發難治型骨髓瘤；fludarabine 為淋巴清除的一部分 |
| [NCT05998928](https://clinicaltrials.gov/study/NCT05998928) | Phase 2 | 未知 | 10 | BCMA-GPRC5D CAR-T 用於已接受三線以上治療的骨髓瘤 |
| [NCT07045909](https://clinicaltrials.gov/study/NCT07045909) | Phase 2 | 招募中 | 30 | Anitocabtagene autoleucel 用於新診斷骨髓瘤，結果尚未公布 |
| [NCT07735637](https://clinicaltrials.gov/study/NCT07735637) | Phase 3 | 招募中 | 750 | AZD0120 CAR-T 對比自體移植用於新診斷骨髓瘤，結果尚未公布 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39365257](https://pubmed.ncbi.nlm.nih.gov/39365257/) | 2025 | Cohort | Blood | 真實世界 cilta-cel 用於復發/難治型骨髓瘤的安全性與療效 |
| [35333600](https://pubmed.ncbi.nlm.nih.gov/35333600/) | 2022 | Cohort | J Clin Oncol | BCMA 與 CD19 CAR-T 合併治療骨髓瘤的長期追蹤 |
| [38659046](https://pubmed.ncbi.nlm.nih.gov/38659046/) | 2024 | Cohort | J Hematol Oncol | LEGEND-2 試驗五年追蹤，長期緩解與存活 |
| [42144192](https://pubmed.ncbi.nlm.nih.gov/42144192/) | 2026 | 未分類 | Transplant Cell Ther | 腎功能不全與淋巴清除方案（Flu/Cy 對比 bendamustine）對 CAR-T 結果的影響 |
| [41019073](https://pubmed.ncbi.nlm.nih.gov/41019073/) | 2025 | 未分類 | Front Immunol | BCMA CAR-T 治療後的長期追蹤 |
| [40154960](https://pubmed.ncbi.nlm.nih.gov/40154960/) | 2025 | 未分類 | J Immunother Cancer | BCMA CAR-T 的長期結果 |
| [10553260](https://pubmed.ncbi.nlm.nih.gov/10553260/) | 1999 | 回顧 | Hematol Oncol Clin North Am | 異體移植的移植物抗惡性腫瘤效應，涵蓋骨髓瘤 |
| [31058154](https://pubmed.ncbi.nlm.nih.gov/31058154/) | 2019 | 前臨床/影像 | Front Med | [18F]-Fludarabine 用於血液惡性腫瘤的 PET 顯影 |
| [31024917](https://pubmed.ncbi.nlm.nih.gov/31024917/) | 2019 | Review | Front Med | PET 影像在多發性骨髓瘤的應用 |
| [38645784](https://pubmed.ncbi.nlm.nih.gov/38645784/) | 2024 | Review | Tzu Chi Med J | 台灣造血幹細胞移植的近期進展 |

上述文獻皆未以 fludarabine 單藥研究骨髓瘤療效；其中 PMID 42144192 最接近，但討論的是淋巴清除方案選擇，而非療效證明。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58036 | FLUDARABIN EBEWE SOL FOR INJ 50MG/2ML | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-60491 | FLUDALYM LYOPHILISATE FOR SOLUTION FOR INJECTION OR INFUSION 50MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-64955 | FLUDARABINE PHOSPHATE POWDER FOR SOLUTION FOR INJECTION OR INFUSION 50MG | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（嘌呤類似物） |
| 骨髓抑制風險 | 高（可造成長期血球低下與深度淋巴細胞減少） |
| 致吐性分級 | 低至中度 |
| 監測項目 | CBC（含分類）、肝腎功能、神經毒性徵象、感染監測 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

詳細警語請參考原廠仿單。

## 安全性考量

安全性資訊請參考原廠仿單。

另依本報告所整理的預測評估：Fludarabine 經腎臟清除，腎功能不全時毒性風險升高，需依腎功能調整劑量；並需留意神經毒性、長期血球低下與伺機性感染。

## 結論與下一步

**決策：Hold**

**理由：**
Fludarabine 在骨髓瘤中的角色是移植處置與 CAR-T 淋巴清除的背景用藥，沒有以其本身為研究變數、直接針對骨髓瘤的研究，TxGNN 高分並不等同臨床證據。僅可在既有的移植或細胞治療方案內作為處置成分，不宜視為單藥抗骨髓瘤選項。

**若要推進需要：**
- 能分離 fludarabine 貢獻的比較性研究（例如不同淋巴清除方案的對照）
- 補齊作用機轉資料與香港仿單的警語、禁忌與適應症文字
- 限定於移植或細胞治療方案使用，並依腎功能調整劑量
- 建立神經毒性、血球低下與感染的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

