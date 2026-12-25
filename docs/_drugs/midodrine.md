---
layout: default
title: Midodrine
parent: 僅模型預測 (L5)
nav_order: 586
drugbank_id: DB00211
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Midodrine"
predicted_indications: ["variably protease-sensitive prionopathy", "faciodigitogenital syndrome", "attention deficit-hyperactivity disorder", "hypotensive disorder", "attention deficit hyperactivity disorder, inattentive type", "sinoatrial node disease", "monogenic obesity", "specific developmental disorder", "obsolete hypertelorism (disease)", "sinoatrial block"]
description: "Midodrine：預測新適應症為Variably protease-sensitive prionopathy（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Midodrine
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

## Midodrine: Variably protease-sensitive prionopathy
{: .text-alpha }

## 一句話總結

Midodrine 是一種周邊 α1 腎上腺素受體促效劑，原本用於姿位性（直立性）低血壓、多系統萎縮及姿勢性心搏過速症候群相關症狀。
TxGNN 模型預測分數最高的新適應症是**朊病毒相關疾病 (variably protease-sensitive prionopathy)**，但該預測沒有任何臨床試驗或文獻支持。
本報告改以證據最充分的**低血壓性疾患 (Hypotensive disorder)** 為主要評估對象，目前有 **1 個臨床試驗**和 **19 篇文獻**，但此適應症與現有用途高度重疊，並非真正的新適應症。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Variably protease-sensitive prionopathy |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5（低血壓性疾患）；L5（排名第 1 的預測） |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Proceed with Guardrails（低血壓性疾患）；其他預測為 Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Midodrine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Midodrine hydrochloride 會形成一種活性代謝物 desglymidodrine，其為 alpha 1 受體致效劑，透過活化小動脈及靜脈血管系統的 α 腎上腺素受體而發揮作用，使血管張力增加並使血壓升高。Desglymidodrine 不會刺激心臟的 β 腎上腺素受體。」英文原文："Midodrine hydrochloride forms an active metabolite, desglymidodrine, that is an alpha 1 -agonist, and exerts its actions via activation of the alpha-adrenergic receptors of the arteriolar and venous vasculature, producing an increase in vascular tone and elevation of blood pressure. Desglymidodrine does not stimulate cardiac beta-adrenergic receptors."（[DailyMed: midodrine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6705af-bb72-4edb-863a-93a351bd6dba)，版本日期 2026-11-12；查閱日期 2026-11-19）。根據已知資訊，Midodrine 是前驅藥，其活性代謝物 desglymidodrine 會刺激小動脈與靜脈上的 α1 受體，增加血管張力並提升血壓。因此它直接針對低血壓狀態，包括神經性姿位性低血壓。

低血壓性疾患與藥物既有的姿位性低血壓適應症在病理生理上高度重疊，所以模型給出高分並不意外。需要強調的是，這個預測大致只是重述現有用途，**不能算真正的藥物再利用發現**。

其他高分預測則缺乏合理依據：
- **朊病毒相關疾病、Aarskog-Scott 症候群（faciodigitogenital syndrome）、單基因肥胖、已廢棄的 hypertelorism 條目**：機轉上沒有關聯；這些分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。
- **注意力不足過動症（ADHD）**：Midodrine 是周邊 α1 促效劑，中樞神經穿透有限，與 guanfacine 等 α2 促效劑不同。僅有的 1 篇文獻是日本直立調節障礙的描述性研究，不能證明對 ADHD 有效。
- **竇房結疾病、竇房傳導阻滯**：Midodrine 可能造成反射性心搏過緩，在這類患者身上更像是安全警訊，而非治療機會。

---

## 臨床試驗證據

（低血壓性疾患）

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02893553](https://clinicaltrials.gov/study/NCT02893553) | Phase 2 | 完成 | 21 | 探討將脊髓損傷低血壓患者的血壓恢復正常後，對腦血流的影響；樣本小、族群特定，結果外推性有限 |

其他 9 項預測（含朊病毒相關疾病、ADHD 等）目前無相關臨床試驗登記。

---

## 文獻證據

（低血壓性疾患，依類型與相關性挑選）

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25644760](https://pubmed.ncbi.nlm.nih.gov/25644760/) | 2015 | RCT | Hepatology | 比較 terlipressin＋白蛋白與 midodrine＋octreotide＋白蛋白治療肝腎症候群 |
| [38123372](https://pubmed.ncbi.nlm.nih.gov/38123372/) | 2024 | Review | Revue Neurologique | 姿位性低血壓的回顧與專家立場聲明 |
| [38205630](https://pubmed.ncbi.nlm.nih.gov/38205630/) | 2024 | Review（科學聲明） | Hypertension | 美國心臟協會對高血壓成人合併姿位性低血壓的科學聲明 |
| [41941194](https://pubmed.ncbi.nlm.nih.gov/41941194/) | 2026 | Review | JAMA Internal Medicine | 姿位性低血壓的處置，指出常合併仰臥高血壓與餐後低血壓 |
| [28050656](https://pubmed.ncbi.nlm.nih.gov/28050656/) | 2017 | 共識建議 | Journal of Neurology | 神經性姿位性低血壓與相關仰臥高血壓的篩檢、診斷及治療共識 |
| [32979782](https://pubmed.ncbi.nlm.nih.gov/32979782/) | 2020 | Review | Autonomic Neuroscience | 姿位性低血壓的藥物治療 |
| [2480881](https://pubmed.ncbi.nlm.nih.gov/2480881/) | 1989 | Review | Drugs | Midodrine 的藥理特性及在姿位性低血壓與繼發性低血壓的治療應用 |
| [37978969](https://pubmed.ncbi.nlm.nih.gov/37978969/) | 2024 | Review（專家意見） | Gastroenterology | AGA 對肝硬化使用血管活性藥物與靜脈白蛋白的臨床實務更新 |
| [31996627](https://pubmed.ncbi.nlm.nih.gov/31996627/) | 2020 | Review | Continuum | 姿位性低血壓的處置，著重神經性類型 |
| [35029940](https://pubmed.ncbi.nlm.nih.gov/35029940/) | 2022 | Review | American Family Physician | 姿位性低血壓的實用處理方式 |

其他預測中，ADHD 與竇房結疾病各僅有 1 篇間接相關的觀察性研究（PMID 42351284、24634993），不足以支持療效。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68204 | MIDODRINE SUBSTIPHARM TABLETS 2.5MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-68183 | MIDORINE TABLETS 2.5MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-67094 | MIDODRINE HYDROCHLORIDE TABLETS USP 2.5MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方製劑。

<!-- review:begin hk-lic-20261201s-midodrine-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為單方、有效狀態。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-midodrine-1 -->

---

<!-- review:begin hk-lf-20261225-midodrine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Midodrine 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | midodrine hydrochloride | 3 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-midodrine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：腎上腺嗜鉻細胞瘤、交感神經副神經節瘤、腎上腺癌、十二指腸癌、小腸癌、心臟癌、甲狀腺毒症、甲狀腺機能亢進、Graves 病。此資料來自知識圖譜，並非仿單內容，需對照原廠仿單確認。
- **藥物交互作用**：共記錄 81 筆，以下為已列出者的主要項目。
  - 中度：epinephrine、ephedrine、isometheptene、bupropion、lorcaserin、phentermine、diethylpropion、mazindol、sibutramine、trospium、rolapitant、glycerol phenylbutyrate（多為其他擬交感神經或血管收縮類藥物）
  - 輕度：ranitidine、cimetidine、metformin
- **臨床需留意的風險**（依機轉與預測分析）：仰臥高血壓、尿滯留、心搏過緩，尤其與其他血管收縮劑或抑制房室傳導／減慢心率的藥物併用時。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails（僅限低血壓性疾患）；其餘預測為 Hold**

**理由：**
- 低血壓性疾患有 1 個已完成的 Phase 2 試驗與多篇綜述支持，且機轉合理，但這大致等同現有適應症，不算新發現。
- 排名最高的朊病毒相關疾病及 ADHD、竇房結疾病等預測都沒有實質證據，部分更有安全疑慮，應維持 Hold。

**若要推進需要：**
- 取得香港衛生署核准仿單，釐清許可證的核准適應症、警語與禁忌症
- 補充作用機轉資料（MOA）
- 對低血壓性疾患，需有更大規模的對照試驗，並建立仰臥高血壓與心率的監測計畫
- 排除或重新審視 TxGNN 模型（深度學習）中明顯不合理的預測（如已廢棄的 hypertelorism 條目）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: midodrine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6705af-bb72-4edb-863a-93a351bd6dba) |
| 2026-12-01 | 「三張皆單方、有效」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

