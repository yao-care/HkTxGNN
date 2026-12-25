---
layout: default
title: Lithium Carbonate
parent: 僅模型預測 (L5)
nav_order: 535
evidence_level: L5
indication_count: 10
monitor_inn: "LITHIUM CARBONATE"
predicted_indications: ["pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia", "myosclerosis", "brachyolmia-amelogenesis imperfecta syndrome", "brachydactyly-syndactyly syndrome", "Behr syndrome", "WHIM syndrome", "combined immunodeficiency due to moesin deficiency"]
last_modified_at: 2026-11-24
description: "Lithium Carbonate：預測新適應症為假性軟骨發育不全 (Pseudoachondroplasia)（證據等級 L5）。原適應症：本次整理的資料中，香港許可證未載明核准適應症文字"
---

# Lithium Carbonate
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

## 碳酸鋰（Lithium Carbonate）：從雙相情緒障礙到假性軟骨發育不全
{: .text-alpha }

## 一句話總結

碳酸鋰是情緒穩定劑，知識圖譜中記錄的相關用途包括雙相情緒障礙、類風濕性關節炎等。
TxGNN 模型預測它可能對**假性軟骨發育不全 (Pseudoachondroplasia)** 有效，
但目前**沒有任何臨床試驗或直接相關文獻**支持，屬於僅有模型預測的階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次整理的資料中，香港許可證未載明核准適應症文字；知識圖譜記錄的相關關係包含雙相情緒障礙、躁鬱症、類風濕性關節炎等（非核准適應症） |
| 預測新適應症 | 假性軟骨發育不全 (Pseudoachondroplasia) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Lithium Carbonate 作用機轉（非官方翻譯）：「肌醇-1（或 4）-單磷酸酶 1 抑制劑；肝醣合成酶激酶-3 抑制劑」。英文原文："Inositol-1(or 4)-monophosphatase 1 inhibitor; Glycogen synthase kinase-3 inhibitor"（[ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知藥理學，鋰會抑制 GSK-3β，並調節 Wnt 訊號與自噬作用。

假性軟骨發育不全由 COMP 基因突變引起，會造成軟骨細胞內質網壓力與細胞外基質缺陷。鋰對 Wnt 與自噬的調節，理論上可能與軟骨細胞壓力有關，但這純屬推測，本次資料中沒有任何研究支持。

此分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無直接研究假性軟骨發育不全的文獻。

<!-- review:begin hk-lt-20261225-lithium_carbonate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Lithium Carbonate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01046786](https://clinicaltrials.gov/study/NCT01046786) | Safety and Feasibility of Umbilical Cord Blood Cell Transplant Into Injured Spinal Cord | Phase 1/2 | Completed | 8 | Queen Mary Hospital · Prince of Wales Hospital | 2010-01 – 2013-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-lithium_carbonate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66420 | CAMCOLIT CONTROLLED RELEASE TABLETS 400MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-60530 | PMS-LITHIUM CARBONATE CAP 300MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-62229 | APO-LITHIUM CARBONATE CAPSULES 300MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-67216 | LITHIUM CARBONATE ESSENTIAL PHARMA TABLETS 250MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-62228 | APO-LITHIUM CARBONATE CAPSULES 150MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-lithium_carbonate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lithium Carbonate 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lithium carbonate | 7 |
| 註冊證持有商 | HIND WING CO LTD | 6 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lithium_carbonate-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：腎臟疾病、認知障礙、甲狀腺功能低下（含黏液水腫、先天性甲狀腺功能低下）、乾癬、猝死性心臟驟停、心臟傳導疾病、尿崩症（含中樞性）等。
- **藥物交互作用**：共查得 100 筆，以下為部分範例：
  - 重大：Bupropion、Lorcaserin
  - 中度：Acarbose、Famotidine、Metformin、Pioglitazone、Morphine、Metronidazole、Clarithromycin 等
  - 輕微：Doxycycline、Epinephrine、Acetylsalicylic acid

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有臨床試驗或直接相關文獻，證據等級為 L5。
- 鋰的機轉與假性軟骨發育不全之間的連結缺乏資料支持，且鋰具有腎臟、甲狀腺等安全性風險，不宜在缺乏證據下推進。

**若要推進需要：**
- 補齊藥物作用機轉資料
- 取得香港仿單的警語與禁忌資訊
- 進行 COMP 突變軟骨細胞或動物模型的前臨床研究
- 評估鋰在兒童骨骼疾病族群的風險效益

**其他候選的備註：** 在 TxGNN 其他預測中，WHIM 症候群（分數 0.9956）的機轉相對較可解釋（鋰可提升嗜中性白血球數），但同樣沒有任何臨床證據，仍屬假說層級。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-12-01 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

