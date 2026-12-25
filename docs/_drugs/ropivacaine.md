---
layout: default
title: Ropivacaine
parent: 中證據等級 (L3-L4)
nav_order: 787
drugbank_id: DB00296
evidence_level: L3
indication_count: 4
last_modified_at: 2026-11-24
description: "Ropivacaine：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L3）。原適應症：目前許可證資料未列出核准適應症"
monitor_inn: "Ropivacaine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "nephrogenic syndrome of inappropriate antidiuresis", "dysthymic disorder"]
---

# Ropivacaine
{: .fs-9 }

證據等級: **L3** | 預測適應症: **4** 個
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

## Ropivacaine：從局部麻醉到偏頭痛
{: .text-alpha }

## 一句話總結

Ropivacaine 是長效醯胺類局部麻醉藥，在香港已有注射劑型上市。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，
目前有 **2 個臨床試驗**和 **3 篇文獻**支持這個方向，但證據以小型試驗與觀察性研究為主。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前許可證資料未列出核准適應症 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9965 |
| 證據等級 | L3 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold（以研究問題持續追蹤） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ropivacaine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ropivacaine 屬於胺基醯胺類局部麻醉劑，以純 S-(-)-鏡像異構物形式供應。局部麻醉劑可阻斷神經衝動的產生與傳導，推測其機轉為提高神經電興奮的閾值、減緩神經衝動的傳播，以及降低動作電位的上升速率。」英文原文："Ropivacaine is a member of the amino amide class of local anesthetics and is supplied as the pure S-(-)-enantiomer. Local anesthetics block the generation and the conduction of nerve impulses, presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential."（[DailyMed: Naropin (ropivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb6583ff-cde4-4280-aa5b-0bea2b844792)，版本日期 2026-07-17；查閱日期 2026-11-19）。根據已知資訊，Ropivacaine 是長效醯胺類局部麻醉藥，可阻斷電壓門控鈉通道，降低痛覺神經的傳導。

在偏頭痛的應用上，它是以區域神經或神經節阻斷的方式使用，例如蝶顎神經節 (sphenopalatine ganglion) 阻斷、星狀神經節阻斷與扳機點注射。這些做法可能調節與頭痛相關的三叉神經血管與副交感神經路徑。

需要注意，這種作用是局部且屬於處置性質，並非全身性作用，與一般口服偏頭痛藥物是不同的使用方式。其餘預測對象（腦幹先兆偏頭痛、腎因性抗利尿不適當症候群、輕度憂鬱症）缺乏臨床試驗與文獻。腦幹先兆偏頭痛的高分可能只反映與偏頭痛的本體論相近性；後兩者機轉上缺乏合理連結，高分可能是模型假象。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03666663](https://clinicaltrials.gov/study/NCT03666663) | Phase 4 | 完成 | 10 | 以麻醉藥行蝶顎神經節阻斷 vs 安慰劑預防成人偏頭痛（隨機雙盲）；樣本極小，未提供結果 |
| [NCT00680823](https://clinicaltrials.gov/study/NCT00680823) | 不適用 | 完成 | 150 | 椎旁肌肉注射 Ropivacaine 治療兒童急診頭痛；頭痛類型不一定是偏頭痛，未提供結果 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35331152](https://pubmed.ncbi.nlm.nih.gov/35331152/) | 2022 | 世代研究 | BMC Anesthesiology | 觀察超音波導引星狀神經節阻斷能否緩解偏頭痛疼痛並改善生活品質 |
| [17244105](https://pubmed.ncbi.nlm.nih.gov/17244105/) | 2007 | 世代研究 | Pain Medicine | 評估 Ropivacaine 扳機點注射於重度偏頭痛 12 週的預防效果 |
| [24284858](https://pubmed.ncbi.nlm.nih.gov/24284858/) | 2013 | 病例系列／技術報告 | Pain Physician | 改良經鼻蝶顎神經節阻斷技術，用於頭痛與顏面疼痛 |

---

<!-- review:begin hk-lt-20261225-ropivacaine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ropivacaine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07006168](https://clinicaltrials.gov/study/NCT07006168) | Effects Of Intra-Operative Intra-Articular Cocktail Injection In Patella Open Reduction And Internal Fixation | Phase 4 | Recruiting | 56 | Queen Mary Hospital, The University of Hong Kong | 2024-11-01 – 2027-07-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ropivacaine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42883 | NAROPIN INJ 10MG/ML | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-42882 | NAROPIN INJ 7.5MG/ML | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-42881 | NAROPIN INJ 2MG/ML | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持有廠商為 Aspen Pharmacare Asia Limited。

<!-- review:begin hk-lic-20261201s-ropivacaine-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為單一成分且有效，持有廠商為 Aspen Pharmacare Asia Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ropivacaine-1 -->

---

<!-- review:begin hk-lf-20261225-ropivacaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ropivacaine 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ropivacaine hydrochloride | 3 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ropivacaine-1 -->

## 安全性考量

- **禁忌症（知識圖譜推論，非仿單內容）**：TxGNN 知識圖譜顯示的相關疾病包括慢性阻塞性肺病、氣喘、呼吸衰竭、腎臟疾病、肝臟疾病、膽道疾病、心血管疾病、心臟病、重症肌無力、神經肌肉接合部疾病、丁醯膽鹼酯酶缺乏症、腸阻塞、麻痺性腸阻塞、顱內高壓、尿道狹窄等。這些僅供風險提示，須以正式仿單為準。
- **藥物交互作用**：資料庫共記錄 64 筆。已列出的中度交互作用包括 Obeticholic acid、Morphine (liposomal)、Deferasirox、Fostamatinib；其餘多為輕度或等級未知（如 Cimetidine、Clarithromycin、Miconazole、Epinephrine 等）。

正式的仿單警語與禁忌症尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛的支持證據僅有一個 n=10 的 Phase 4 小型試驗、一個非偏頭痛專屬的兒童頭痛試驗，以及觀察性研究，尚無足以支持 L1/L2 的已完成 Phase 3 或 Phase 2/3 RCT。
- 香港仿單的警語與禁忌症資料缺口屬於阻斷性，無法完成初步安全性篩選。

**若要推進需要：**
- 取得並解析香港衛生署的仿單（警語、禁忌症、核准適應症）
- 取得作用機轉的完整資料
- 取得上述兩個試驗的結果，並尋找較大型的隨機對照試驗（針對偏頭痛的神經阻斷處置）
- 確認給藥途徑與劑型（神經節阻斷、扳機點注射）是否與現有注射劑許可範圍相符
- 其餘預測適應症（腦幹先兆偏頭痛、腎因性抗利尿不適當症候群、輕度憂鬱症）暫不建議推進

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Naropin (ropivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb6583ff-cde4-4280-aa5b-0bea2b844792) |
| 2026-12-01 | 「三張皆單一成分且有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

