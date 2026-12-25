---
layout: default
title: Palivizumab
parent: 僅模型預測 (L5)
nav_order: 659
evidence_level: L5
indication_count: 10
monitor_inn: "PALIVIZUMAB"
predicted_indications: ["benign neoplasm of tongue", "epiglottis neoplasm", "cervical neuroblastoma", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "tumor of testis and paratestis", "cystic neoplasm", "schwannoma of jugular foramen", "mesenchymoma", "thyroglossal duct cyst"]
last_modified_at: 2026-11-24
description: "Palivizumab：預測新適應症為良性舌部腫瘤（證據等級 L5）。原適應症：呼吸道融合病毒感染"
---

# Palivizumab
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

## Palivizumab：從呼吸道融合病毒感染到良性舌部腫瘤
{: .text-alpha }

## 一句話總結

Palivizumab 是針對呼吸道融合病毒（RSV）的單株抗體，知識圖譜中記錄的原用途為 RSV 感染。
TxGNN 模型預測它可能對**良性舌部腫瘤 (Benign Neoplasm of Tongue)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 呼吸道融合病毒感染（知識圖譜記錄；香港許可證未載明適應症文字） |
| 預測新適應症 | 良性舌部腫瘤 |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Palivizumab 作用機轉（非官方翻譯）：「融合醣蛋白 F0 抑制劑」。英文原文："Fusion glycoprotein F0 inhibitor"（[ChEMBL CHEMBL1201586 (palivizumab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201586)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Palivizumab 是一種人源化單株抗體，標靶為 RSV 的 F 蛋白，作用是中和病毒。

這個機轉與良性舌部腫瘤的生物學之間，**找不到合理的關聯**。藥物對腫瘤組織沒有已知的標靶或作用路徑。0.9994 的高分來自 TxGNN 模型（深度學習），較可能反映模型學到的相關疾病之間的相似性，而非生物學上的依據。

同一份預測清單中的其他項目（會厭腫瘤、頸部神經母細胞瘤、下咽良性腫瘤、口底良性腫瘤、睪丸及睪丸旁腫瘤、囊性腫瘤、頸靜脈孔神經鞘瘤、間葉瘤、甲狀舌管囊腫）同樣沒有機轉或臨床證據支持，整體看來像是模型的系統性偏差。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-palivizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Palivizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04938830](https://clinicaltrials.gov/study/NCT04938830) | Clesrovimab (MK-1654) in Infants and Children at Increased Risk for Severe Respiratory Syncytial Virus (RSV) Disease (MK-1654-007) | Phase 3 | Completed | 1003 | Prince of Wales Hospital ( Site 0926) · Tuen Mun Hospital ( Site 0927) | 2021-11-30 – 2025-08-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-palivizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64445 | SYNAGIS SOLUTION FOR INJECTION 100MG/1ML | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-64446 | SYNAGIS SOLUTION FOR INJECTION 50MG/0.5ML | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單一成分製劑，持有人為 AstraZeneca Hong Kong Limited。

<!-- review:begin hk-lic-20261201s-palivizumab-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單一成分製劑，持有人為 AstraZeneca Hong Kong Limited，狀態皆為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-palivizumab-1 -->

<!-- review:begin hk-lf-20261225-palivizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Palivizumab 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | palivizumab | 2 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-palivizumab-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型運算，沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- 抗 RSV F 蛋白抗體與良性舌部腫瘤之間沒有合理的機轉連結，不建議投入資源。

**若要推進需要：**
- 取得 DrugBank 的作用機轉資料，確認是否有 RSV 以外的標靶。
- 取得香港衛生署的仿單，補齊核准適應症與安全性資訊（警語、禁忌）。
- 若要認真考慮此預測，需先有機轉假說與前臨床數據（如細胞或動物模型）作為依據。
- 優先檢視 TxGNN 預測是否只反映模型學到的相關疾病之間的相似性，再決定是否繼續評估其他腫瘤類預測。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1201586 (palivizumab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201586) |
| 2026-12-01 | 「兩張…狀態皆有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

