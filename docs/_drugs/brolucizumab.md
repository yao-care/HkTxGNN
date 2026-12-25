---
layout: default
title: Brolucizumab
parent: 僅模型預測 (L5)
nav_order: 132
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Brolucizumab：預測新適應症為核 DNA 異常所致的粒線體氧化磷酸化疾患 (Mitochondrial oxidative phosphorylation disord…（證據等級 L5）。原適應症：黃斑部病變（macular degeneration）"
monitor_inn: "BROLUCIZUMAB"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "esophageal varices without bleeding", "esophageal varices with bleeding", "exocrine pancreatic insufficiency"]
---

# Brolucizumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Brolucizumab：從黃斑部病變到核 DNA 異常所致的粒線體氧化磷酸化異常
{: .text-alpha }

## 一句話總結

Brolucizumab 是一種抗 VEGF-A 的單鏈抗體片段，原本用於黃斑部病變（新生血管性年齡相關黃斑部病變）的治療。
TxGNN 模型預測它可能對**核 DNA 異常所致的粒線體氧化磷酸化疾患**有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 黃斑部病變（macular degeneration） |
| 預測新適應症 | 核 DNA 異常所致的粒線體氧化磷酸化疾患 (Mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies) |
| TxGNN 預測分數 | 0.9967 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Brolucizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Brolucizumab 是一種人類 VEGF 抑制劑。Brolucizumab 會與 VEGF-A 的三種主要異構體（例如 VEGF 110、VEGF 121 及 VEGF 165 ）結合，從而阻止其與受體 VEGFR-1 及 VEGFR-2 交互作用。藉由抑制 VEGF-A，brolucizumab 可抑制內皮細胞增生、新生血管形成及血管通透性。」英文原文："Brolucizumab is a human VEGF inhibitor. Brolucizumab binds to the three major isoforms of VEGF-A (e.g., VEGF 110, VEGF 121, and VEGF 165 ), thereby preventing interaction with receptors VEGFR-1 and VEGFR-2. By inhibiting VEGF-A, brolucizumab suppresses endothelial cell proliferation, neovascularization, and vascular permeability."（[DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d)，版本日期 2026-10-26；查閱日期 2026-11-19）。根據已知資訊，Brolucizumab 是抗 VEGF-A 的單鏈抗體片段（scFv），其在新生血管性黃斑部病變中的療效已被證實。

然而，目前沒有資料顯示 VEGF-A 抑制與核 DNA 異常導致的粒線體氧化磷酸化功能障礙之間存在明確的機轉關聯。若要建立連結，也許可從粒線體疾病併發的視網膜血管問題著手，但這純屬推測。TxGNN 分數雖高，但該分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，不能視為生物學上的證據。

**其他預測適應症（同樣僅為模型預測，無臨床試驗或文獻）：**

| 預測適應症 | TxGNN 分數 | 證據等級 | 說明 |
|-----------|-----------|---------|------|
| 食道靜脈曲張伴出血 | 0.9912 | L5 | VEGF 理論上與內臟血管新生和門脈高壓有關，但本藥為玻璃體內注射，且抗 VEGF 藥物有出血風險，對出血性疾病是安全疑慮 |
| 食道靜脈曲張未出血 | 0.9912 | L5 | 理由同上，給藥途徑與目標組織皆不吻合 |
| 外分泌胰臟功能不全 | 0.9907 | L5 | 未發現可信的機轉關聯，治療以胰酵素replacement為主 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-brolucizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Brolucizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05710471](https://clinicaltrials.gov/study/NCT05710471) | Treatment of Recalcitrant Neovascular AMD Using Brolocizumab With Immediate T&E | Phase 4 | Completed | 30 | Grantham Hospital | 2022-07-25 – 2023-08-30 |
| [NCT03802630](https://clinicaltrials.gov/study/NCT03802630) | Assessing the Efficacy and Safety of Brolucizumab Versus Aflibercept in Patients With Visual Impairment Due to Macular Edema Secondary to Branch Retin… | Phase 3 | Terminated | 450 | Novartis Investigative Site | 2019-07-02 – 2021-07-26 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-brolucizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67008 | BEOVU SOLUTION FOR INJECTION 6MG/0.05ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-67009 | BEOVU SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 6MG/0.05ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單一成分製劑，持證商為 NOVARTIS PHARMACEUTICALS (HK) LIMITED。

<!-- review:begin hk-lic-20261201s-brolucizumab-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單一成分製劑、現行有效，持證商為 NOVARTIS PHARMACEUTICALS (HK) LIMITED。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-brolucizumab-1 -->

<!-- review:begin hk-lf-20261225-brolucizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Brolucizumab 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | brolucizumab | 2 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-brolucizumab-1 -->

## 安全性考量

- **知識圖譜中記載的禁忌相關疾病**：葡萄膜炎、虹膜疾病、睫狀體疾病、全葡萄膜炎、眼部感染性疾病、結膜炎。這些來自知識圖譜的藥物－疾病關聯，並非仿單原文，需對照原廠仿單確認。
- **推論的風險**：抗 VEGF 藥物若全身性使用，有出血風險，這對預測的食道靜脈曲張出血適應症特別值得注意。

其餘警語、禁忌症與藥物交互作用資料目前無法取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都只有模型分數，沒有臨床試驗、文獻或可驗證的機轉支持（證據等級 L5）。
- Brolucizumab 為玻璃體內注射的眼科用藥，與預測的全身性疾病在給藥途徑和目標組織上不符，且缺乏作用機轉與仿單安全性資料。

**若要推進需要：**
- 取得詳細的作用機轉資料，並驗證與預測適應症的生物學關聯
- 取得香港衛生署仿單的警語與禁忌症
- 進行文獻與臨床試驗檢索，確認是否存在任何前臨床或臨床證據
- 評估給藥途徑的可行性（玻璃體內注射與全身性疾病的落差）
- 優先評估各預測適應症中生物學合理性較高者，並完整評估出血相關安全風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d) |
| 2026-12-01 | 「兩張均單一成分、現行有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

