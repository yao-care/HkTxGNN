---
layout: default
title: Trifluoperazine
parent: 僅模型預測 (L5)
nav_order: 908
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "TRIFLUOPERAZINE"
predicted_indications: ["manic bipolar affective disorder"]
description: "Trifluoperazine：預測新適應症為躁型雙相情感疾患 (manic bipolar affective disorder)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Trifluoperazine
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

## Trifluoperazine: 躁型雙相情感疾患 (manic bipolar affective disorder)
{: .text-alpha }

## 一句話總結

Trifluoperazine 是吩噻嗪（phenothiazine）類抗精神病藥物，原本用於思覺失調症與焦慮治療。
TxGNN 模型預測它可能對**躁型雙相情感疾患 (Manic Bipolar Affective Disorder)** 有效，
但目前**沒有相關臨床試驗**，僅有數篇間接相關的文獻，證據以模型預測為主。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 躁型雙相情感疾患 (manic bipolar affective disorder) |
| TxGNN 預測分數 | 0.9951 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Trifluoperazine 作用機轉（非官方翻譯）：「血清素 2a（5-HT2a）受體拮抗劑；血清素 2c（5-HT2c）受體拮抗劑；類 D2 多巴胺受體拮抗劑」。英文原文："Serotonin 2a (5-HT2a) receptor antagonist; Serotonin 2c (5-HT2c) receptor antagonist; D2-like dopamine receptor antagonist"（[ChEMBL CHEMBL1257040 (trifluoperazine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257040)，CC BY-SA 3.0；查閱日期 2026-12-01）。依藥物類別推論，Trifluoperazine 是吩噻嗪類抗精神病藥，主要作用為阻斷多巴胺 D2 受體。

D2 阻斷是抗精神病藥緩解急性躁狂與精神病性激動的共同機轉，因此在生物學上，用於躁型雙相情感疾患具有合理性。思覺失調症與躁症在症狀上有重疊（如精神病症狀、激動），這也是模型給出高分的可能原因。

需要強調的是，0.9951 的分數僅為計算預測。目前資料中沒有任何試驗或研究直接評估 Trifluoperazine 用於躁症，這個連結仍屬間接、以藥物類別為基礎的推論。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下文獻均為間接相關，沒有直接評估 Trifluoperazine 治療躁症的 RCT。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [17017818](https://pubmed.ncbi.nlm.nih.gov/17017818/) | 2006 | Review | J Clin Psychiatry | 回顧典型與非典型抗精神病藥對原發或共病焦慮症狀的療效 |
| [11279762](https://pubmed.ncbi.nlm.nih.gov/11279762/) | 2001 | Review | Cochrane Database Syst Rev | Clotiapine 用於急性精神病性疾病的鎮靜與安撫 |
| [40926568](https://pubmed.ncbi.nlm.nih.gov/40926568/) | 2026 | Review | J Appl Toxicol | 吩噻嗪衍生物對細胞凋亡的影響；其臨床用途包括思覺失調症與雙相情感疾患的躁症 |
| [39202628](https://pubmed.ncbi.nlm.nih.gov/39202628/) | 2024 | Review | Medicina (Kaunas) | 口部垂直型運動障礙（「兔子」症候群）的系統性回顧 |
| [19461391](https://pubmed.ncbi.nlm.nih.gov/19461391/) | 2009 | Review | J Psychiatr Pract | 抗精神病藥於懷孕期間的使用與安全性 |
| [30601177](https://pubmed.ncbi.nlm.nih.gov/30601177/) | 2021 | Review | Am J Ther | 哺乳期使用精神科藥物的安全性評分系統 |
| [24943390](https://pubmed.ncbi.nlm.nih.gov/24943390/) | 2014 | Cohort | J Clin Psychopharmacol | 烏干達精神科醫院對精神病性疾患的處方型態調查 |
| [42813637](https://pubmed.ncbi.nlm.nih.gov/42813637/) | 2026 | 遺傳可藥性分析 | Curr Drug Targets | 以孟德爾隨機化找出雙相情感疾患潛在治療標的基因 |
| [20851282](https://pubmed.ncbi.nlm.nih.gov/20851282/) | 2010 | Case report | Gen Hosp Psychiatry | Risperidone 引起口吃的個案；提及 trifluoperazine 亦有類似報告 |
| [19164500](https://pubmed.ncbi.nlm.nih.gov/19164500/) | 2010 | Case report | J Psychopharmacol | Ziprasidone 引起自發性性高潮的個案；提及 trifluoperazine 亦有類似報告 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67926 | NEUROCLIN TABLETS 5MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-09272 | APO-TRIFLUOPERAZINE TAB 5MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-09271 | APO-TRIFLUOPERAZINE TAB 1MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-67218 | MODALINA TABLETS 2MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-67217 | MODALINA TABLETS 1MG | 單一成分 | HIND WING CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-trifluoperazine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Trifluoperazine 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | trifluoperazine (as hydrochloride) | 5 |
| 註冊證持有商 | HIND WING CO LTD | 5 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-trifluoperazine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自知識圖譜，非仿單內容）：
  - 神經系統：癲癇、阿茲海默症、神經抑制劑惡性症候群、遲發性運動障礙、舌-顏面-口部運動障礙、多系統萎縮
  - 心血管與自律神經：姿勢性低血壓、姿勢性直立心搏過速症候群、低血壓
  - 血液：嗜中性白血球低下、顆粒球缺乏症、血小板低下、貧血（含巨球性貧血）
  - 肝膽：肝病、肝硬化、脂肪肝、肝炎、膽囊疾病
  - 眼科：青光眼、視覺障礙、失明、視網膜疾病、視網膜炎
  - 其他：良性攝護腺肥大、女性乳癌
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 重大 (Major)：Bupropion、Morphine
  - 中度 (Moderate)：Acarbose、Famotidine、Epinephrine、Hydrocortisone、Metformin、Pioglitazone、Atropine、Loperamide、Hyoscyamine、Amphotericin B 等

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測與藥物類別層級的機轉推論，沒有任何臨床試驗，文獻也都是間接相關，證據等級為 L4。
- 知識圖譜顯示多項禁忌疾病，且仿單的警語與禁忌資料尚未取得，無法進行安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊警語、禁忌與核准適應症。
- 補充 DrugBank 的作用機轉資料，以完成機轉連結分析。
- 搜尋並評估 Trifluoperazine 直接用於躁症的臨床研究，或與現行躁症標準治療比較的證據。
- 針對 Major 等級交互作用與知識圖譜標示的禁忌疾病，制定風險評估與監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1257040 (trifluoperazine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257040) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

