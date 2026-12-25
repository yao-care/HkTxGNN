---
layout: default
title: Niraparib
parent: 僅模型預測 (L5)
nav_order: 622
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Niraparib"
predicted_indications: ["epiglottis neoplasm", "cystic neoplasm", "benign neoplasm of hypopharynx", "benign neoplasm of tongue", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "tumor of testis and paratestis", "pre-malignant neoplasm", "inner ear neoplasm", "schwannoma of jugular foramen"]
description: "Niraparib：預測新適應症為Epiglottis neoplasm（證據等級 L5）。香港藥劑製品註冊：5 張（有效 4 張）"
---

# Niraparib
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

## Niraparib: Epiglottis neoplasm
{: .text-alpha }

## 一句話總結

Niraparib 是一種 PARP 抑制劑，原本用於卵巢上皮惡性腫瘤與原發性腹膜癌等婦科腫瘤。
TxGNN 模型預測它可能對**囊性腫瘤 (Cystic Neoplasm)** 有效，目前有 **3 個臨床試驗**（均未完成）和 **10 篇文獻**與此方向相關，但實際證據多集中於漿液性子宮內膜癌與卵巢漿液性癌，與原適應症高度相近。

> 說明：預測排名第 1 的是「會厭腫瘤 (epiglottis neoplasm)」，但該項僅有模型預測、完全沒有試驗或文獻。本報告以證據最充分的第 2 名「囊性腫瘤」為主要評估對象。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Epiglottis neoplasm |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5（嚴格依規則，無已完成之 RCT；實際上有 Phase 2 試驗進行中，系統評為 L2，見下方說明） |
| 香港上市 | 上市中（有效許可證 4 張／共 5 張） |
| 許可證數 | 5 張（有效 4 張） |
| 建議決策 | Hold（可列為研究性問題，持續追蹤） |

**證據等級說明：** 資料中的系統評級為 L2，但依本報告判定規則，L2 需有「已完成」的 Phase 2/3 RCT。目前相關試驗為進行中（NCT04716686）、已提前終止（NCT04159155）或撤案（NCT05289648），無一完成，故保守判定為 L3 以下；僅有已發表的世代研究與前臨床研究，實際接近 **L3–L4**。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Niraparib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Niraparib為PARP酶（包括PARP-1及PARP-2）的抑制劑，此等酶參與DNA修復。體外研究顯示，niraparib所誘導的細胞毒性可能涉及抑制PARP酶活性，以及增加PARP-DNA複合物的形成，進而導致DNA損傷、細胞凋亡及細胞死亡。」英文原文："Niraparib is an inhibitor of PARP enzymes, including PARP-1 and PARP-2, that play a role in DNA repair. In vitro studies have shown that niraparib-induced cytotoxicity may involve inhibition of PARP enzymatic activity and increased formation of PARP-DNA complexes resulting in DNA damage, apoptosis, and cell death."（[DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d)，版本日期 2026-07-28；查閱日期 2026-11-19）。根據已知資訊，Niraparib 是 PARP 抑制劑，透過同源重組缺陷（HRD）造成的合成致死機制殺傷腫瘤細胞，在卵巢癌與腹膜癌的療效已被證實。

「囊性腫瘤」是範圍很廣的本體論標籤，從現有證據看，它實際對應的是漿液性／囊性婦科腫瘤（如漿液性子宮內膜癌、高惡性度漿液性卵巢癌）。這類腫瘤常有 HRD 與染色體不穩定性，分子特徵與卵巢漿液性癌相似，機轉上確實可能適用 PARP 抑制劑。

但也需注意：此預測與 Niraparib 已核准的卵巢／腹膜適應症高度重疊，新穎性有限，且「囊性腫瘤」未必代表一個獨立疾病。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04716686](https://clinicaltrials.gov/study/NCT04716686) | Phase 2 | 招募中 | 83 | Niraparib 單藥用於漿液性子宮內膜癌的維持與復發治療；尚無結果 |
| [NCT04159155](https://clinicaltrials.gov/study/NCT04159155) | Phase 2/3 | 提前終止 | 11 | 加拿大多臂多階段隨機試驗，評估漿液性或 p53 突變子宮內膜癌的前線與維持治療；僅收 11 人，無可用療效資料 |
| [NCT05289648](https://clinicaltrials.gov/study/NCT05289648) | Early Phase 1 | 撤案 | 0 | 高惡性度子宮內膜癌術前使用 Niraparib 的探索性試驗；未收案，無資料 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [40473279](https://pubmed.ncbi.nlm.nih.gov/40473279/) | 2025 | 臨床試驗方案 | BMJ Open | Niraparib 維持治療用於 III/IV 期或復發漿液性子宮癌的 Phase 2 試驗設計 |
| [41323499](https://pubmed.ncbi.nlm.nih.gov/41323499/) | 2025 | 世代研究 | Pathol Oncol Res | F1CDx 基因體檢測評估 HRD，用以指引高惡性度漿液性卵巢癌的 PARP 抑制劑治療 |
| [42157333](https://pubmed.ncbi.nlm.nih.gov/42157333/) | 2026 | 世代研究 | Clin Epigenetics | 以 HRR 基因啟動子甲基化建立預測 PARP 抑制劑療效與無惡化存活的列線圖 |
| [42442041](https://pubmed.ncbi.nlm.nih.gov/42442041/) | 2026 | 世代研究 | Gynecol Oncol | 評估 BRCA 野生型高惡性度漿液性癌中 HRD 檢測的實務價值，並探討 MYC 擴增作為替代標記 |
| [31466953](https://pubmed.ncbi.nlm.nih.gov/31466953/) | 2019 | 病例報告 | BMJ Case Rep | Niraparib 維持治療用於卵巢癌合併腦轉移的病例 |
| [41520277](https://pubmed.ncbi.nlm.nih.gov/41520277/) | 2026 | 前臨床 | Cancer Biol Ther | 以高惡性度漿液性癌球體與類器官評估 Carboplatin 合併 PARP 抑制劑的效果 |
| [34321239](https://pubmed.ncbi.nlm.nih.gov/34321239/) | 2021 | 前臨床 | Cancer Res | RAD51C 啟動子甲基化喪失導致高惡性度漿液性卵巢癌對 PARP 抑制劑產生抗藥性 |
| [41465250](https://pubmed.ncbi.nlm.nih.gov/41465250/) | 2025 | 前臨床 | Int J Mol Sci | 以蛋白質體學分析 PARP 抑制劑在高惡性度漿液性卵巢癌細胞中的多重藥理作用 |

（另有 2 篇前臨床研究：PMID 40702505、41214101，主題為卵巢癌幹細胞亞型與 Claudin-4，與 Niraparib 直接關聯較弱，未列入表中。）

---

<!-- review:begin hk-lt-20261225-niraparib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Niraparib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Queen Mary Hospital | 2019-02-28 – 2028-07-05 |
| [NCT04284852](https://clinicaltrials.gov/study/NCT04284852) | Niraparib Maintenance in Patients With Advanced Ovarian Cancer at Neoadjuvant Setting | Phase 2 | Completed | 20 | The University of Hong Kong | 2020-05-01 – 2023-10-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-niraparib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65945 | ZEJULA CAPSULES 100MG | 單一成分 | ZAI LAB (HONG KONG) LIMITED | 已註銷 |
| HK-67238 | ZEJULA CAPSULES 100MG | 單一成分 | ZAI LAB (HONG KONG) LIMITED | 有效 |
| HK-68295 | AKEEGA TABLETS 50MG/500MG | 複方 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-68296 | AKEEGA TABLETS 100MG/500MG | 複方 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |

上表列出其中 4 張（共 5 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-niraparib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Niraparib 在資料中有 5 項註冊，其中 4 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | niraparib (as tosilate) | 2 |
| 有效成分組合（註冊名單原文） | abiraterone acetate; niraparib (as tosilate) | 2 |
| 註冊證持有商 | ZAI LAB (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | JOHNSON & JOHNSON (HONG KONG) LTD. | 2 |
| 製劑類別 | 單一成分 | 2 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-niraparib-1 -->

## 細胞毒性

Niraparib 屬於抗腫瘤藥物（PARP 抑制劑，標靶藥物類）。本報告所編整的資料缺乏細胞毒性相關細節，請參考原廠仿單的警語與注意事項。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（PARP 抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單（資料中提及有骨髓抑制與高血壓風險） |
| 監測項目 | 至少應包含血液學參數（CBC）與血壓，詳細請參考仿單 |

---

## 安全性考量

- **藥物交互作用**：資料庫共查得 100 筆交互作用，以下為部分代表：
  - **嚴重 (Major)**：Deferiprone、Samarium (153Sm) lexidronam
  - **中度 (Moderate)**：Acetylsalicylic acid（阿斯匹靈）、Apixaban、Dipyridamole、Cilostazol、Abciximab、Alteplase、Bivalirudin 等抗凝血／抗血小板藥物；以及 I-131 Iobenguane、Ibritumomab tiuxetan、Strontium chloride Sr-89 等放射性藥物
  - 整體而言，與抗凝血／抗血小板藥物及放射性藥物併用時需特別留意出血與骨髓抑制風險。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數極高，但支持證據僅限於進行中、終止或撤案的子宮內膜漿液性癌試驗，沒有任何已完成的 RCT；且「囊性腫瘤」本身是寬泛標籤，與原適應症高度重疊，新穎性有限。
- 其餘 9 個預測（如會厭腫瘤、各種良性腫瘤、內耳腫瘤等）完全沒有臨床或文獻證據，其中良性腫瘤因 Niraparib 的毒性（骨髓抑制、高血壓）風險效益比不佳，不建議推進。

**若要推進需要：**
- 釐清「囊性腫瘤」實際對應的具體疾病（如漿液性子宮內膜癌），改以明確疾病名稱重新評估
- 追蹤 NCT04716686 的試驗結果
- 補充作用機轉（MOA）資料
- 取得香港衛生署核准仿單，確認適應症、警語與禁忌症
- 若考慮漿液性子宮內膜癌，需建立 HRD 生物標記篩選與血液學／血壓監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

