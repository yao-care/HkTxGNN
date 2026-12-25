---
layout: default
title: Roxadustat
parent: 僅模型預測 (L5)
nav_order: 790
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Roxadustat：預測新適應症為乾眼症 (Dry Eye Syndrome)（證據等級 L5）。原適應症：難治性貧血 (Refractory Anemia)"
monitor_inn: "ROXADUSTAT"
predicted_indications: ["dry eye syndrome", "bone Paget disease", "dentinogenesis imperfecta", "squamous cell carcinoma"]
---

# Roxadustat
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

## Roxadustat：從難治性貧血到乾眼症
{: .text-alpha }

## 一句話總結

Roxadustat 是一種 HIF 脯胺醯羥化酶（HIF-PH）抑制劑，原本用於難治性貧血（在歐洲核准用於慢性腎臟病所致貧血）。
TxGNN 模型預測它可能對**乾眼症 (Dry Eye Syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬於模型預測階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 難治性貧血 (Refractory Anemia) |
| 預測新適應症 | 乾眼症 (Dry Eye Syndrome) |
| TxGNN 預測分數 | 0.9951 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Roxadustat 作用機轉（非官方翻譯）：「缺氧誘導因子脯胺醯羥化酶抑制劑」。英文原文："Hypoxia-inducible factor prolyl hydroxylase inhibitor"（[ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據一般藥理知識，Roxadustat 是 HIF 脯胺醯羥化酶抑制劑，可穩定 HIF-1α/2α，進而促進紅血球生成素的產生，因此用於貧血治療。

HIF 穩定化理論上可能影響角膜與結膜上皮的缺氧反應、發炎與血管新生，這是預測與乾眼症之間可能的連結。但 HIF 活化也可能促進病理性新生血管，對眼表面反而不利。此連結目前屬於推測，0.9951 的分數僅為電腦運算預測。

原適應症（貧血）與乾眼症在疾病性質上差異大，相似度分析尚待進行。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-roxadustat-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Roxadustat 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01750190](https://clinicaltrials.gov/study/NCT01750190) | A Study of Roxadustat for the Treatment of Anemia in Participants With Chronic Kidney Disease and Not Receiving Dialysis | Phase 3 | Completed | 922 | Investigational Site | 2012-11-05 – 2018-09-24 |
| [NCT01414075](https://clinicaltrials.gov/study/NCT01414075) | Study of Roxadustat (FG-4592) to Correct Anemia in Newly Initiated Dialysis Participants Not on Erythropoiesis-Stimulating Agent Treatment | Phase 2 | Completed | 60 | Hong Kong | 2011-07-21 – 2013-01-10 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-roxadustat-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68440 | EVRENZO CAPSULES 50MG | 單一成分 | FIBROGEN INTERNATIONAL (HONG KONG) LIMITED | 有效 |
| HK-68439 | EVRENZO CAPSULES 20MG | 單一成分 | FIBROGEN INTERNATIONAL (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單方製劑，持有者為 FIBROGEN INTERNATIONAL (HONG KONG) LIMITED。

<!-- review:begin hk-lic-20261201s-roxadustat-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單方製劑，狀態有效，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-roxadustat-1 -->

---

<!-- review:begin hk-lf-20261225-roxadustat-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Roxadustat 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | roxadustat | 2 |
| 註冊證持有商 | FIBROGEN INTERNATIONAL (HONG KONG) LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-roxadustat-1 -->

## 安全性考量

- **藥物交互作用**：藥理資料庫顯示 roxadustat 作用於 EGLN2（egl-9 家族 HIF 2），即其 HIF-PH 抑制的標的，屬藥理作用靶點，並非臨床上的藥物交互作用，也沒有分級資料。
- **其他預測適應症的注意事項**：HIF 穩定化與腫瘤進展、血管新生相關，若未來考慮用於腫瘤相關適應症（如鱗狀細胞癌）須特別謹慎。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有模型預測（L5），沒有臨床試驗或文獻佐證，且機轉連結屬推測。
- HIF 活化可能促進病理性新生血管，對眼表面的安全性尚不明確。

**若要推進需要：**
- 取得香港衛生署核准仿單，確認警語、禁忌症與核准適應症
- 補充完整的作用機轉資料
- 進行乾眼症相關的文獻回顧與前臨床研究（眼表缺氧、發炎與新生血管模型）
- 評估給藥途徑的可行性（目前僅有口服膠囊，眼科應用可能需要局部劑型）
- 評估 HIF 穩定化的全身性與眼部安全性風險

---

### 其他預測適應症（供參考）

| 排名 | 預測適應症 | TxGNN 分數 | 證據等級 | 建議 |
|------|-----------|-----------|---------|------|
| 2 | 骨 Paget 氏病 (Bone Paget Disease) | 0.9912 | L5 | Hold |
| 3 | 牙本質發育不全 (Dentinogenesis Imperfecta) | 0.9906 | L5 | Hold |
| 4 | 鱗狀細胞癌 (Squamous Cell Carcinoma) | 0.9902 | L5 | Hold |

以上三項同樣沒有臨床試驗或文獻支持，機轉連結薄弱。其中鱗狀細胞癌因 HIF 穩定化可能促進腫瘤進展，需特別謹慎。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329) |
| 2026-12-01 | 「兩張…狀態有效」→「上表所列均為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

