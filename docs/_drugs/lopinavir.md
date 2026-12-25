---
layout: default
title: Lopinavir
parent: 僅模型預測 (L5)
nav_order: 538
evidence_level: L5
indication_count: 3
monitor_inn: "LOPINAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Lopinavir：預測新適應症為猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection)（證據等級 L5）。原適應症：知識圖譜中記錄的 HIV 感染、愛滋病"
---

# Lopinavir
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Lopinavir：從 HIV 感染到猴免疫缺陷病毒感染
{: .text-alpha }

## 一句話總結

Lopinavir 是 HIV 蛋白酶抑制劑，知識圖譜中記錄的原適應症為 HIV 感染與愛滋病。
TxGNN 模型預測它可能對**猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection)** 有效。
目前**無臨床試驗**，僅有 **3 篇**前臨床動物研究文獻，且這些研究是在多藥合併療法中使用 lopinavir，屬間接支持，並非人類新適應症的證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的 HIV 感染、愛滋病（香港許可證資料中未載明核准適應症文字） |
| 預測新適應症 | 猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 6 張） |
| 許可證數 | 6 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Lopinavir 作用機轉（非官方翻譯）：「第1型人類免疫缺乏病毒蛋白酶抑制劑」。英文原文："Human immunodeficiency virus type 1 protease inhibitor"（[ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，lopinavir 是 HIV 蛋白酶抑制劑，通常與 ritonavir 合併使用，其對 HIV 的療效是此預測的基礎。

SIV 是與 HIV 親緣相近的慢病毒，其蛋白酶與 HIV-1 蛋白酶結構相似，而 HIV-1 蛋白酶正是 lopinavir 的已知標靶，因此機轉上的類推有一定合理性。

不過，SIV 感染是非人類靈長類的疾病模型，並非人類臨床適應症。現有文獻多屬獼猴研究，且 lopinavir 是合併療法的一部分，只能間接支持其原本的 HIV 用途，不能視為針對此疾病的直接證據。因此依規則，證據等級定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | 前臨床動物研究 | Journal of Virology | 4 隻感染 SIVmac251 的食蟹猴接受 7 天四藥抗病毒治療，觀察病毒快速下降的動態 |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | 前臨床動物研究 | Microbes and Infection | 建構帶有 HIV-1 蛋白酶基因的 SHIV-pr，可感染恆河猴，作為蛋白酶抑制劑體內療效試驗的工具 |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | 前臨床動物研究 | Journal of Virological Methods | 2 隻慢性感染 SHIV 89.6P 的恆河猴口服 AZT、3TC 與 lopinavir/ritonavir 28 天，評估對 CD8 亞群的影響 |

<!-- review:begin hk-lt-20261225-lopinavir-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Lopinavir 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00931463](https://clinicaltrials.gov/study/NCT00931463) | A Trial of 2 Options for Second Line Combination Antiretroviral Therapy Following Virological Failure of a Standard Non-nucleoside Reverse Transcripta… | Phase 4 | Completed | 558 | Queen Elizabeth Hospital | 2009-09 – 2013-08 |
| [NCT04276688](https://clinicaltrials.gov/study/NCT04276688) | Lopinavir/ Ritonavir, Ribavirin and IFN-beta Combination for nCoV Treatment | Phase 2 | Completed | 127 | University of Hong Kong, Queen Mary Hospital | 2020-02-10 – 2020-03-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-lopinavir-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68129 | LOPINAVIR AND RITONAVIR TABLETS USP 200MG/50MG | 複方 | CHEMILL PHARMA LIMITED | 有效 |
| HK-65831 | LOPINAVIR AND RITONAVIR TABLETS USP 200MG/50MG | 複方 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-55200 | KALETRA TAB | 複方 | ABBVIE LIMITED | 有效 |
| HK-66676 | LOPINAVIR AND RITONAVIR TABLETS USP 100MG/25MG | 複方 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-66612 | LOPINAVIR AND RITONAVIR TABLETS USP 200MG/50MG | 複方 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

（另有 1 張許可證 HK-48165，品名為 KALETRA ORAL SOL，由 AbbVie 持有，此處依規定最多列 5 張。）

<!-- review:begin hk-lf-20261225-lopinavir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lopinavir 在資料中有 6 項註冊，其中 5 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lopinavir; ritonavir | 5 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 1 |
| 註冊證持有商 | ABBVIE LIMITED | 1 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 複方 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lopinavir-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單內容）：長 QT 症候群、尖端扭轉型心室頻脈、胰臟炎、肝病、肝硬化、慢性 B 型與 C 型肝炎、高血糖、糖尿病及酮酸中毒、高三酸甘油脂血症、高膽紅素血症、心臟傳導疾病、房室傳導阻滯、心肌病變、冠狀動脈疾病、血友病等。
- **藥物交互作用**：共查得 65 筆，以下為部分範例：
  - 重度：Dolasetron、Papaverine（皆可能與心律相關風險有關，需審慎評估）
  - 中度：Acarbose、Dapagliflozin、Metformin、Levofloxacin、Ondansetron、Palonosetron、Famotidine 及多種瀉劑
  - 輕度：Cimetidine、Clotrimazole

完整警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測的疾病是非人類靈長類的動物模型，不是人類臨床適應症，且僅有間接的前臨床合併療法研究，沒有直接針對此疾病評估 lopinavir 單獨作用的研究。
- 此預測對人類的臨床轉化價值有限，目前不適合推進。

**若要推進需要：**
- 明確此預測的目標用途（如作為 HIV 藥物的動物模型驗證，或其他應用）
- 補充 lopinavir 的詳細作用機轉資料
- 取得香港仿單的核准適應症、警語與禁忌症
- 有針對 lopinavir 單藥在 SIV 模型中的直接研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

