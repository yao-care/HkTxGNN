---
layout: default
title: Pentobarbital
parent: 僅模型預測 (L5)
nav_order: 677
drugbank_id: DB00312
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Pentobarbital"
predicted_indications: ["obesity disorder", "manic bipolar affective disorder", "hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "obsolete hypertelorism (disease)", "major affective disorder", "frontorhiny", "monogenic obesity", "trichotillomania"]
description: "Pentobarbital：預測新適應症為肥胖症 (obesity disorder)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Pentobarbital
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Pentobarbital: 肥胖症 (obesity disorder)
{: .text-alpha }

## 一句話總結

Pentobarbital（戊巴比妥）是巴比妥類鎮靜安眠藥，原本用於癲癇、失眠、癲癇重積狀態及腦缺血等。
TxGNN 模型預測它可能對**肥胖症 (Obesity Disorder)** 有效，但目前**沒有臨床試驗**，檢索到的 20 篇文獻幾乎都是動物實驗，且 Pentobarbital 多半只是實驗中的麻醉劑，**並不支持**這個預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肥胖症 (obesity disorder) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Pentobarbital 作用機轉（非官方翻譯）：「GABA-A受體；陰離子通道正向異位調節劑」。英文原文："GABA-A receptor; anion channel positive allosteric modulator"（[ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448)，CC BY-SA 3.0；查閱日期 2026-11-19）。一般已知 Pentobarbital 是 GABA-A 受體的正向異位調節劑，產生中樞神經抑制與鎮靜效果，這解釋了它在癲癇與失眠的用途。

然而，鎮靜與中樞抑制並沒有合理的減重途徑。檢索到的文獻主題為胰島素代謝、下視丘對脂肪的調控、瘦素模擬肽與糖尿病心臟重塑等，沒有任何一篇評估 Pentobarbital 治療肥胖。Pentobarbital 出現在這些文章中，很可能只是動物實驗的麻醉劑。

因此，0.9999 的高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，並非生物學證據，缺乏臨床或實驗支持，應視為訊號不足的預測。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下為與肥胖相關的代表性文獻，皆為前臨床研究，無人體療效研究：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39563316](https://pubmed.ncbi.nlm.nih.gov/39563316/) | 2024 | 前臨床 | Cardiovascular diabetology | Lipoxin A4 改善糖尿病相關心臟重塑與功能，與 Pentobarbital 無關 |
| [7649094](https://pubmed.ncbi.nlm.nih.gov/7649094/) | 1995 | 前臨床 | Endocrinology | Zucker 肥胖大鼠胰島素周轉；Pentobarbital 僅作麻醉 |
| [12424750](https://pubmed.ncbi.nlm.nih.gov/12424750/) | 2003 | 回顧 | Medicinal research reviews | 肝臟胰島素敏感物質（HISS）與胰島素抗性的測定方法 |
| [34072024](https://pubmed.ncbi.nlm.nih.gov/34072024/) | 2021 | 前臨床 | Molecules | 巴西栗種子萃取物降低小鼠焦慮、血脂與體重；Pentobarbital 僅用於增強睡眠實驗 |
| [28347670](https://pubmed.ncbi.nlm.nih.gov/28347670/) | 2017 | 前臨床 | Brain research | 口服瘦素模擬肽在小鼠下視丘的定位；Pentobarbital 用於安樂死 |
| [19321699](https://pubmed.ncbi.nlm.nih.gov/19321699/) | 2009 | 前臨床 | Am J Physiol Regul Integr Comp Physiol | 高脂飲食兔的腎臟交感神經反應；Pentobarbital 僅作麻醉 |
| [15893702](https://pubmed.ncbi.nlm.nih.gov/15893702/) | 2005 | 前臨床 | Autonomic neuroscience | 胃電刺激調節大鼠孤束核神經元活動；Pentobarbital 僅作麻醉 |
| [9145938](https://pubmed.ncbi.nlm.nih.gov/9145938/) | 1997 | 前臨床 | Physiology & behavior | 下視丘腹內側核損傷降低大鼠進食後產熱；Pentobarbital 僅作麻醉 |
| [34445005](https://pubmed.ncbi.nlm.nih.gov/34445005/) | 2021 | 前臨床 | Nutrients | 藤黃果皮萃取物在 Pentobarbital 睡眠試驗中有喚醒效果 |
| [11172479](https://pubmed.ncbi.nlm.nih.gov/11172479/) | 2001 | 前臨床 | Metabolism | 口服尼古丁降低肥胖大鼠脂肪組織 TNF-α 表現 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-33177 | DORMINAL INJ 20% (VET) | 單一成分 | ALFAMEDIC LIMITED | 有效 |

<!-- licenses:end -->

此產品品名標示為獸用（VET），製造商為 ALFAMEDIC LIMITED（狀態見上表）。

<!-- review:begin hk-lic-20261201s-pentobarbital-1 -->

> **查核更正（2026-12-01）**：原文為「製造商為 ALFAMEDIC LIMITED，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-pentobarbital-1 -->

---

<!-- review:begin hk-lf-20261225-pentobarbital-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pentobarbital 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pentobarbital sodium | 1 |
| 註冊證持有商 | ALFAMEDIC LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pentobarbital-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單文字，僅供參考）：
  - 肝臟：肝衰竭、肝病、肝性昏迷／肝性腦病變
  - 呼吸：慢性阻塞性肺病、阻塞性睡眠呼吸中止症
  - 代謝／血液：紫質症（porphyria）、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血
  - 心血管：高血壓、低血壓、心臟病
  - 其他：腎臟病、膽囊疾病、物質濫用／依賴、焦慮及神經症
- **藥物交互作用**：資料庫共 100 筆，其中 **Morphine 為 Major（重大）**，合併使用會加重中樞與呼吸抑制。其餘多為 Moderate，如 Doxycycline、Hydrocortisone、Dexamethasone、Bupropion、Aprepitant、Metronidazole 等；Pyridoxine、Cimetidine 為 Minor。
- 巴比妥類另有耐受性、依賴性、呼吸抑制及過量風險。

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 肥胖症預測僅來自模型分數，沒有臨床試驗，文獻中的 Pentobarbital 多僅為動物實驗的麻醉劑，機轉上也無減重依據（L5）。
- 同時，Pentobarbital 具依賴與呼吸抑制風險，且香港唯一許可證為獸用產品，不適合推進人體用途。

**其他預測適應症概覽：**
- 失眠（分數 0.9997，L4）：與原適應症一致，屬於標示內使用而非真正的再利用。文獻皆為草藥或其他化合物的動物實驗，且巴比妥類因耐受、依賴與治療窗窄已非首選。
- 躁症（0.9999，L4）與重度情感疾患（0.9993，L4）：僅有 1960 年代的歷史性臨床經驗報告，無現代對照試驗，現有指引藥物更安全。
- 其餘預測（高維生素症、16p11.2 微缺失症候群、單基因肥胖、拔毛症等）：僅有模型預測，無文獻或試驗，也無合理機轉，皆為 Hold。

**若要推進需要：**
- 取得 Pentobarbital 的作用機轉資料與香港仿單的警語及禁忌內容
- 針對預測適應症進行人體相關的系統性文獻回顧，區分「作為麻醉劑」與「作為治療藥物」的研究
- 若仍想探索，先建立前臨床試驗證據並完成風險效益評估，再考慮臨床設計

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448) |
| 2026-12-01 | 「製造商為 ALFAMEDIC LIMITED，狀態為有效…」→「製造商為 ALFAMEDIC LIMITED（狀態見上表…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

