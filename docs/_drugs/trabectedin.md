---
layout: default
title: Trabectedin
parent: 僅模型預測 (L5)
nav_order: 892
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "TRABECTEDIN"
predicted_indications: ["female breast carcinoma"]
description: "Trabectedin：預測新適應症為女性乳癌 (female breast carcinoma)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Trabectedin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Trabectedin: 女性乳癌 (female breast carcinoma)
{: .text-alpha }

## 一句話總結

Trabectedin（曲貝替定）是一種源自海洋生物的抗腫瘤藥物，原本用於卵巢癌治療。
TxGNN 模型預測它可能對**女性乳癌 (Female Breast Carcinoma)** 有效，
目前有 **1 個臨床試驗**登記（但為 QT 間期安全性研究，非療效試驗）和 **20 篇文獻**，其中包含數項乳癌的 Phase 2 研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 女性乳癌 (female breast carcinoma) |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold（列為研究問題，待補充證據） |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Trabectedin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Trabectedin 是一種烷化藥物，可與 DNA 小溝中的鳥嘌呤殘基結合，形成加成物，並使 DNA 螺旋向大溝彎曲。加成物的形成會引發一連串事件，可能影響 DNA 結合蛋白（包括某些轉錄因子）及 DNA 修復路徑的後續活性，進而擾亂細胞週期並最終導致細胞死亡。」英文原文："Trabectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death."（[DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea)，版本日期 2026-06-29；查閱日期 2026-11-19）。Trabectedin 會結合 DNA 小溝並使鳥嘌呤 N2 烷基化，造成 DNA 損傷，這些損傷須經由轉錄偶聯核苷酸切除修復處理。同源重組缺陷的細胞（例如 BRCA1/2 突變的乳癌腫瘤）據報告對此藥特別敏感。

卵巢癌與乳癌在 BRCA 相關的 DNA 修復缺陷上有共同的生物學基礎。文獻亦指出，Trabectedin 可減少腫瘤相關巨噬細胞 (TAM)，調節腫瘤微環境，前臨床研究顯示它可能增強 IL-12 在三陰性乳癌中的免疫治療效果。

需要注意的是，TxGNN 的高分 (0.9973) 屬於計算預測，不能取代臨床證據。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | Phase 2 | 完成 | 76 | 評估單次劑量 Trabectedin 對晚期實體腫瘤患者 QT 間期的影響；屬藥理／安全性設計，不支持乳癌療效結論 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25239225](https://pubmed.ncbi.nlm.nih.gov/25239225/) | 2014 | Phase 2 試驗 | Clin Breast Cancer | 比較兩種給藥方案，評估 Trabectedin 單藥用於接受過蒽環類與紫杉類治療後晚期乳癌的療效與安全性 |
| [24692579](https://pubmed.ncbi.nlm.nih.gov/24692579/) | 2014 | Phase 2 試驗 | Ann Oncol | 評估 Trabectedin 用於 BRCA1/2 種系突變、已接受治療的轉移性乳癌 |
| [27266804](https://pubmed.ncbi.nlm.nih.gov/27266804/) | 2016 | Phase 2 試驗 | Clin Breast Cancer | 依 XPG 基因表現，評估荷爾蒙受體陽性、HER2 陰性晚期乳癌的療效 |
| [19114300](https://pubmed.ncbi.nlm.nih.gov/19114300/) | 2009 | Phase 1 | Eur J Cancer | Trabectedin 合併 Doxorubicin 用於晚期軟組織肉瘤與乳癌（38 例，其中乳癌 9 例） |
| [26592307](https://pubmed.ncbi.nlm.nih.gov/26592307/) | 2016 | Review | Expert Opin Investig Drugs | 回顧 Trabectedin 治療乳癌的潛力，包括抑制轉錄調控與減少腫瘤相關巨噬細胞 |
| [27710871](https://pubmed.ncbi.nlm.nih.gov/27710871/) | 2016 | Review | Cancer Treat Rev | Trabectedin 作為 BRCA 缺陷患者的化療選擇 |
| [18410797](https://pubmed.ncbi.nlm.nih.gov/18410797/) | 2008 | Review | Semin Oncol | 蒽環類與紫杉類難治性轉移性乳癌的新興藥物 |
| [39777457](https://pubmed.ncbi.nlm.nih.gov/39777457/) | 2025 | 前臨床 | Cancer Immunol Res | Trabectedin 增強 IL-12 在三陰性乳癌的抗腫瘤效果 |
| [24941346](https://pubmed.ncbi.nlm.nih.gov/24941346/) | 2014 | 前臨床 | Eur Cytokine Netw | Trabectedin 對人類乳癌細胞的抗血管新生作用 |
| [23792433](https://pubmed.ncbi.nlm.nih.gov/23792433/) | 2013 | 前臨床 | Toxicol Lett | Trabectedin 在不同基因型乳癌細胞株中誘導不同的細胞凋亡反應 |

<!-- review:begin hk-lt-20261225-trabectedin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Trabectedin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00113607](https://clinicaltrials.gov/study/NCT00113607) | An Efficacy and Safety Study for Yondelis (Trabectedin) in Patients With Advanced Relapsed Ovarian Cancer | Phase 3 | Completed | 672 | Chai Wan · Hong Kong · Shatin | 2005-04 – 2010-11 |
| [NCT04979442](https://clinicaltrials.gov/study/NCT04979442) | Treatment of Milademetan Versus Trabectedin in Patient With Dedifferentiated Liposarcoma | Phase 3 | Terminated | 175 | Department of Clinical Oncology, Prince of Wales Hospital | 2021-07-14 – 2023-10-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-trabectedin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59078 | YONDELIS FOR INF 1MG | 單一成分 | HIND WING CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-trabectedin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Trabectedin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | trabectedin | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-trabectedin-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（DNA 烷基化類，源自海洋生物） |
| 骨髓抑制風險 | 中至高（文獻指出約 50% 患者出現第 3-4 級嗜中性白血球減少，約 20% 出現血小板減少） |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | CBC（含分類）、肝功能（文獻指出毒性以血液學與肝臟為主） |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

## 安全性考量

- **藥物交互作用**：資料庫共查得 100 筆交互作用，其中部分重點如下：
  - 重大 (Major)：Clarithromycin
  - 中度 (Moderate)：Aprepitant、Dexamethasone、Cimetidine、Metronidazole、Miconazole、Levofloxacin、Simvastatin、Rosuvastatin 等

  使用時應留意併用藥物，尤其是會影響肝臟代謝酵素的藥物。

- **QT 間期**：已有專門研究評估 Trabectedin 對晚期實體腫瘤患者 QT 間期的影響（NCT00786838 與 PMID 21739119），臨床使用時可留意。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 乳癌方面已有數項 Phase 2 單臂或隨機方案比較研究，且機轉（HR 缺陷敏感性、調節腫瘤微環境）具合理性，但登記的臨床試驗屬 QT 安全性研究，並無確認的療效結果，也沒有已完成的 Phase 3 RCT，目前證據等級為 L3，屬研究假說階段。
- 香港許可證資料未載明核准適應症，且安全性警語與禁忌症資料缺漏，尚不足以進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊警語、禁忌症與核准適應症
- 補充 DrugBank 的作用機轉資料
- 逐篇核實乳癌 Phase 2 研究（PMID 25239225、24692579、27266804）的療效結果，特別是 BRCA1/2 突變族群
- 確認是否有以乳癌為主要適應症的療效試驗，並評估 Phase 3 設計的可行性
- 制定血液學與肝功能監測及 DDI 管理計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

