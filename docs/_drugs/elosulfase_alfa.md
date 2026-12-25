---
layout: default
title: Elosulfase Alfa
parent: 僅模型預測 (L5)
nav_order: 313
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "ELOSULFASE ALFA"
predicted_indications: ["Scheie syndrome", "Hurler syndrome", "Sanfilippo syndrome", "camptodactyly, myopia, and fibrosis of the medial rectus muscle of eye", "ptosis-vocal cord paralysis syndrome", "ptosis-strabismus-ectopic pupils syndrome", "ptosis-upper ocular movement limitation-absence of lacrimal punctum syndrome", "congenital Horner syndrome (disease)"]
description: "Elosulfase Alfa：預測新適應症為Scheie 症候群 (Scheie syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Elosulfase Alfa
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Elosulfase Alfa: Scheie 症候群 (Scheie syndrome)
{: .text-alpha }

## 一句話總結

Elosulfase alfa 是重組 N-乙醯半乳糖胺-6-硫酸酯酶（GALNS）酵素替代療法，原本用於黏多醣症（Morquio A，MPS IVA）。
TxGNN 模型預測它可能對 **Scheie 症候群 (Scheie syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持此預測，僅屬模型推論，且機轉上關聯薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Scheie 症候群 (Scheie syndrome) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Elosulfase Alfa 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「黏多醣症是一組溶小體貯積症，由分解代謝葡萄胺聚醣（GAG）所需的特定溶小體酵素缺乏所引起。第IVA型黏多醣症（MPS IVA，Morquio A症候群）的特徵為N-乙醯半乳糖胺-6-硫酸酯酶活性缺失或顯著降低。[…] 細胞將elosulfase alfa攝入溶小體的過程，是由elosulfase alfa末端帶有甘露糖-6-磷酸的寡醣鏈與甘露糖-6-磷酸受體結合所介導。」英文原文："Mucopolysaccharidoses comprise a group of lysosomal storage disorders caused by the deficiency of specific lysosomal enzymes required for the catabolism of glycosaminoglycans (GAG). Mucopolysaccharidosis IVA (MPS IVA, Morquio A Syndrome) is characterized by the absence or marked reduction in N -acetylgalactosamine-6-sulfatase activity. […] Elosulfase alfa uptake by cells into lysosomes is mediated by the binding of mannose-6-phosphate-terminated oligosaccharide chains of elosulfase alfa to mannose-6-phosphate receptors."（[DailyMed: Vimizim (elosulfase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0caa2565-12b2-0ad0-1f9a-273e81c3d4cc)，版本日期 2025-10-30；查閱日期 2026-11-19）。根據已知資訊，Elosulfase alfa 是 GALNS 重組酵素，用來分解硫酸角質素（keratan sulfate）與硫酸軟骨素-6（chondroitin-6-sulfate），在 Morquio A 中的療效已被證實。

Scheie 症候群（MPS I 的較輕型）則是 α-L-艾杜糖醛酸酶（alpha-L-iduronidase）缺乏，累積的是硫酸皮膚素與硫酸乙醯肝素。這是不同的受質，Elosulfase alfa 無法補足 MPS I 缺少的酵素，**機轉上的關聯很弱**。高分可能只反映兩者同屬黏多醣症類別，而非真正的酵素作用重疊。此外，MPS I 已有核准療法（laronidase）。

其他預測疾病的情況：

- **Hurler 症候群**（0.9943）與 **Sanfilippo 症候群**（0.9942）：受質不同，且重組酵素通常無法穿越血腦屏障，對以神經病變為主的 Sanfilippo 尤其不利。
- **其餘五項**（眼瞼下垂相關症候群、先天性 Horner 症候群等，分數介於 0.9902–0.9909）：與 GALNS 代謝途徑無已知關聯，僅為運算預測。

---

## 臨床試驗證據

針對排名第一的預測（Scheie 症候群），目前無相關臨床試驗登記。

作為參考，排名第三的 Hurler 症候群有一項間接相關的試驗：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04532047](https://clinicaltrials.gov/study/NCT04532047) | Phase 1 | 招募中 | 10 | PEARL：溶小體儲積症的產前酵素替代療法安全性與可行性研究；無證據顯示使用 elosulfase alfa，相關性屬間接 |

---

## 文獻證據

針對排名第一的預測（Scheie 症候群），目前無相關文獻。

以下為排名第四（Sanfilippo 症候群）所檢索到的文獻。這些文獻幾乎全部討論 Morquio A，**並未證明對 Sanfilippo 症候群有效**，僅反映現有適應症的證據：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [24810369](https://pubmed.ncbi.nlm.nih.gov/24810369/) | 2014 | RCT | J Inherit Metab Dis | 第 3 期隨機安慰劑對照試驗，評估 elosulfase alfa 治療 Morquio A 的療效與安全性 |
| [25284089](https://pubmed.ncbi.nlm.nih.gov/25284089/) | 2015 | RCT | Mol Genet Metab | 24 週關鍵第 3 期試驗中，多面向次要與複合終點的影響 |
| [27380995](https://pubmed.ncbi.nlm.nih.gov/27380995/) | 2016 | Cohort | Mol Genet Metab | 96 週延伸研究（累計 120 週）的長期耐力與安全性 |
| [27553181](https://pubmed.ncbi.nlm.nih.gov/27553181/) | 2016 | Cohort | J Inherit Metab Dis | 長期治療對呼吸功能的影響 |
| [28535791](https://pubmed.ncbi.nlm.nih.gov/28535791/) | 2017 | Cohort | Orphanet J Rare Dis | 成人 Morquio A 亞群在長期延伸研究中的臨床結果 |
| [27955919](https://pubmed.ncbi.nlm.nih.gov/27955919/) | 2017 | Cohort | Clin Ther | MOR-005 延伸研究的長期免疫原性 |
| [25487082](https://pubmed.ncbi.nlm.nih.gov/25487082/) | 2015 | 其他 | Clin Ther | MOR-004 第 3 期試驗的免疫原性分析 |
| [25234648](https://pubmed.ncbi.nlm.nih.gov/25234648/) | 2014 | 其他 | Clin Pharmacokinet | 第 3 期試驗的藥動學與藥效學評估 |
| [30289033](https://pubmed.ncbi.nlm.nih.gov/30289033/) | 2015 | Review | Expert Rev Endocrinol Metab | Elosulfase alfa 治療 MPS IVA 的回顧 |
| [32014045](https://pubmed.ncbi.nlm.nih.gov/32014045/) | 2020 | Cohort | Orphanet J Rare Dis | 7 萬名新生兒的 Morquio 與其他溶小體疾病篩檢結果，非治療證據 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63775 | VIMIZIM CONCENTRATE FOR SOLUTION FOR INFUSION 1MG/ML | 單一成分 | BIOMARIN PHARMACEUTICAL INC. | 有效 |

<!-- licenses:end -->

製造商為 BioMarin Pharmaceutical Inc.，為單方製劑（狀態見上表）。

<!-- review:begin hk-lic-20261201s-elosulfase_alfa-1 -->

> **查核更正（2026-12-01）**：原文為「，為有效單方製劑。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-elosulfase_alfa-1 -->

---

<!-- review:begin hk-lf-20261225-elosulfase_alfa-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Elosulfase Alfa 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | elosulfase alfa | 1 |
| 註冊證持有商 | BIOMARIN PHARMACEUTICAL INC. | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-elosulfase_alfa-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- Scheie 症候群的預測僅來自模型分數，沒有任何臨床試驗或文獻支持，證據等級為 L5。
- GALNS 的受質與 MPS I 缺乏的酵素不同，機轉上缺乏合理性，且 MPS I 已有核准療法。其他預測疾病也同樣沒有獨立的新適應症證據。

**若要推進需要：**
- 取得詳細的作用機轉資料，並以體外或動物模型驗證 GALNS 是否能影響 MPS I 的受質累積
- 取得香港衛生署核准仿單，補齊警語、禁忌症與交互作用資訊
- 與現有 MPS I 標準療法（laronidase）比較其潛在附加價值
- 在有任何生物學證據前，不建議啟動臨床開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vimizim (elosulfase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0caa2565-12b2-0ad0-1f9a-273e81c3d4cc) |
| 2026-12-01 | 「，為有效單方製劑。…」→「，為單方製劑（狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

