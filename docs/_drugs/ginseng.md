---
layout: default
title: Ginseng
parent: 僅模型預測 (L5)
nav_order: 415
evidence_level: L5
indication_count: 10
monitor_inn: "GINSENG"
predicted_indications: ["drug-induced osteoporosis", "acne (disease)", "severe nonproliferative diabetic retinopathy", "hemorrhagic disease of newborn", "nuclear senile cataract", "cortical cataract", "diabetic retinopathy", "amenorrhea (disease)", "craniostenosis cataract", "mature cataract"]
last_modified_at: 2026-11-24
description: "Ginseng：預測新適應症為藥物誘發性骨質疏鬆 (drug-induced osteoporosis)（證據等級 L5）。原適應症：本報告所整理的資料中未記載核准適應症"
---

# Ginseng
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

## 人參（Ginseng）：從〔無登記適應症資料〕到藥物誘發性骨質疏鬆
{: .text-alpha }

## 一句話總結

人參（Ginseng，DrugBank：DB01404）在香港有含本藥成分的許可證（皆為複方；張數見本頁快速總覽與「香港上市資訊」的許可證表），但本報告所整理的資料中沒有記載核准適應症。
TxGNN 模型預測它可能對**藥物誘發性骨質疏鬆 (drug-induced osteoporosis)** 有效，不過目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測（L5）。
在其他預測方向中，**糖尿病視網膜病變**的文獻最多（20 篇，多為動物與細胞研究），較值得優先追蹤。

<!-- review:begin hk-lic-20261124b-ginseng-1 -->

> **查核更正（2026-11-24）**：原文為「人參（Ginseng，DrugBank：DB01404）在香港有 2 張單一成分許可證，但本報告所整理的資料中沒有記載核准適應症。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-ginseng-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本報告所整理的資料中未記載核准適應症 |
| 預測新適應症 | 藥物誘發性骨質疏鬆 (drug-induced osteoporosis) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。人參含有多種人參皂苷（ginsenosides），一般認為可能影響骨重塑，但本報告所整理的資料並未提供人參與藥物（如糖皮質激素）誘發性骨質疏鬆之間的直接關聯。

由於原適應症資料缺漏，也無法分析原適應症與新適應症之間的關聯。此預測目前只能視為模型提出的假說，尚無臨床試驗與文獻佐證。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 其他預測方向（供參考）

本藥另有數個預測適應症，證據強度不同：

| 預測適應症 | TxGNN 分數 | 證據等級 | 摘要 |
|-----------|-----------|---------|------|
| 糖尿病視網膜病變 | 0.9955 | L4 | 20 篇文獻，多為動物與細胞實驗（Rg1、Rg3、Rd、Rk1 等皂苷），另有綜述與網絡藥理學研究；尚無登記的臨床試驗 |
| 嚴重非增殖性糖尿病視網膜病變 | 0.9971 | L5 | 一項 2026 年韓國紅蔘隨機雙盲試驗（[PMID 42395017](https://pubmed.ncbi.nlm.nih.gov/42395017/)），以深層微血管叢影像為替代指標，族群為一般糖尿病視網膜病變，設計與規模待確認 |
| 痤瘡 | 0.9987 | L4 | 一篇 2019 年紅蔘疏水性萃取物抗痤瘡的前臨床研究（[PMID 30506753](https://pubmed.ncbi.nlm.nih.gov/30506753/)） |
| 新生兒出血症 | 0.9970 | L5 | 唯一連結的試驗（[NCT00719563](https://clinicaltrials.gov/study/NCT00719563)）是美國人參用於癌因性疲憊，與此適應症無關，應為對應上的誤差 |

---

<!-- review:begin hk-lt-20261225-ginseng-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ginseng 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07932600](https://clinicaltrials.gov/study/NCT07932600) | Ginseng-notoginseng Containing Supplement for Chronic Fatigue | N/A | Not Yet Recruiting | 130 | Specialist Clinical Centre for Teaching and Research, School of Chinese Medicine, The University of Hong Kong | 2027-01-01 – 2029-01-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ginseng-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-45214 | HIYA KIOGAN SILVER PILLS | 複方 | MAN HING MEDICINE TRADERS | 有效 |
| HK-45213 | HIYA KIOGAN GOLD PILLS | 複方 | MAN HING MEDICINE TRADERS | 有效 |

<!-- licenses:end -->

含本藥成分的許可證皆為複方（狀態見上表），持證商為 MAN HING MEDICINE TRADERS。

<!-- review:begin hk-lic-20261124d-ginseng-1 -->

> **查核更正（2026-11-24）**：原文為「兩張許可證皆為有效的單一成分許可證，」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-ginseng-1 -->

---

<!-- review:begin hk-lf-20261225-ginseng-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ginseng 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | agarwood; borneol; ginseng; oriental bezoar; snake bile; ursodeoxycholic acid | 2 |
| 註冊證持有商 | MAN HING MEDICINE TRADERS | 2 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ginseng-1 -->

## 安全性考量

- **藥物交互作用**：資料中共有 83 筆交互作用紀錄，以下列出的皆為中度等級，以降血糖藥物為主：
  - 口服降血糖藥：Acarbose、Metformin、Pioglitazone、Glimepiride、Chlorpropamide
  - SGLT2 抑制劑：Canagliflozin、Dapagliflozin、Empagliflozin
  - DPP-4 抑制劑：Alogliptin、Linagliptin
  - GLP-1 類藥物：Albiglutide、Dulaglutide、Semaglutide、Lixisenatide
  - 胰島素類：Insulin aspart、degludec、detemir、glargine、glulisine
  - 其他：Acetylsalicylic acid（阿斯匹靈）

  上述組合在併用時需留意血糖變化，尤其若未來朝糖尿病相關適應症發展，更需要審慎評估。

其餘警語與禁忌症資料不足，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 針對首位預測（藥物誘發性骨質疏鬆），沒有任何試驗或文獻，僅有模型分數，證據等級為 L5。
- 原適應症、作用機轉與仿單安全資料皆缺漏，目前不足以支持推進。

**若要推進需要：**
- 取得香港衛生署的仿單與核准適應症，補齊警語與禁忌症。
- 補充 DrugBank 的作用機轉資料。
- 若要優先評估，建議改以糖尿病視網膜病變為研究問題：先確認 PMID 42395017 的試驗設計、樣本數與結果，再考慮設計對照的 Phase 2 試驗。
- 針對藥物誘發性骨質疏鬆，先做系統性文獻檢索與骨代謝的前臨床驗證。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「人參（Ginseng，DrugBank：DB01404）在香港有 2 張單一成分」→「人參（Ginseng，DrugBank：DB01404）在香」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-24 | 「兩張許可證皆為有效的單一成分許可證，」→「含本藥成分的許可證皆為複方（狀態見上表）」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

