---
layout: default
title: Galantamine
parent: 僅模型預測 (L5)
nav_order: 407
evidence_level: L5
indication_count: 9
monitor_inn: "GALANTAMINE"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "benign shuddering attacks", "extrapyramidal and movement disease", "tremor-nystagmus-duodenal ulcer syndrome", "lingual-facial-buccal dyskinesia", "benign paroxysmal tonic upgaze of childhood with ataxia", "acute intermittent porphyria"]
last_modified_at: 2026-11-24
description: "Galantamine：預測新適應症為心因性運動障礙 (Psychogenic Movement Disorders)（證據等級 L5）。原適應症：知識圖譜中記錄的關聯：阿茲海默症、小腦退化、Reye 症候群、Pick 氏病"
---

# Galantamine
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

## Galantamine：從阿茲海默症到心因性運動障礙
{: .text-alpha }

## 一句話總結

Galantamine 是一種用於阿茲海默症的藥物。TxGNN 模型預測它可能對**心因性運動障礙 (Psychogenic Movement Disorders)** 有效，但目前**沒有任何臨床試驗或文獻**直接研究這個疾病，僅有模型預測支持。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯：阿茲海默症、小腦退化、Reye 症候群、Pick 氏病（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 心因性運動障礙 (Psychogenic Movement Disorders) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Galantamine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「雖然阿茲海默症（AD）認知功能障礙的病因尚未完全明瞭，但已有報告指出，阿茲海默症患者腦內產生乙醯膽鹼的神經元會發生退化。此膽鹼能神經流失的程度與認知功能障礙的程度及類澱粉斑塊（阿茲海默症的神經病理學特徵）的密度相關。[…] Galantamine是一種三級生物鹼，為乙醯膽鹼酯酶的競爭性及可逆性抑制劑。」英文原文："Although the etiology of cognitive impairment in Alzheimer’s disease (AD) is not fully understood, it has been reported that acetylcholine-producing neurons degenerate in the brains of patients with Alzheimer’s disease. The degree of this cholinergic loss has been correlated with degree of cognitive impairment and density of amyloid plaques (a neuropathological hallmark of Alzheimer’s disease). […] Galantamine, a tertiary alkaloid, is a competitive and reversible inhibitor of acetylcholinesterase."（[DailyMed: galantamine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=261889d3-41c8-4655-98f7-41317778e7a1)，版本日期 2026-07-02；查閱日期 2026-11-19）。根據文獻中的描述，galantamine 是乙醯膽鹼酯酶抑制劑，同時是菸鹼型乙醯膽鹼受體的正向異位調節劑。

理論上，膽鹼系統調節可能影響基底核迴路，但心因性運動障礙並沒有已知的膽鹼系統病理基礎。這個連結目前只是推測，沒有數據支持。分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，不能代替臨床證據。

**其他預測適應症（皆為模型預測，供參考）：**

| 排名 | 預測疾病 | TxGNN 分數 | 證據等級 | 備註 |
|------|---------|-----------|---------|------|
| 2 | 慢性抽動症 | 0.9989 | L5 | 無試驗或文獻 |
| 3 | 原發性姿勢性顫抖 | 0.9989 | L5 | 無試驗或文獻 |
| 4 | 良性顫抖發作 | 0.9988 | L5 | 良性自限性疾病，用藥效益有限 |
| 5 | 錐體外徑與運動疾病 | 0.9988 | L5 | 有間接文獻，但無直接研究該疾病的試驗 |
| 6 | 顫抖-眼震-十二指腸潰瘍症候群 | 0.9988 | L5 | 極罕見，且可能加重胃腸潰瘍風險 |
| 7 | 舌-顏面-頰部異動症（對應遲發性運動異常） | 0.9988 | L5 | 僅有類別層級與前臨床間接證據，無 galantamine 專屬臨床試驗 |
| 8 | 兒童良性陣發性向上凝視合併共濟失調 | 0.9988 | L5 | 無證據 |
| 9 | 急性間歇性紫質症 | 0.9971 | L5 | 無證據，且需另行評估用藥安全 |

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首位預測疾病「心因性運動障礙」，目前無相關文獻。

以下為與其他運動相關預測適應症（皆為間接證據）相關的代表性文獻，僅供背景參考，不能視為直接支持：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29553158](https://pubmed.ncbi.nlm.nih.gov/29553158/) | 2018 | 系統性回顧 (Cochrane) | Cochrane Database Syst Rev | 探討膽鹼類藥物用於抗精神病藥誘發的遲發性運動異常，為藥物類別層級的分析 |
| [40224553](https://pubmed.ncbi.nlm.nih.gov/40224553/) | 2025 | 系統性回顧 | Brain Circulation | 回顧阿茲海默症使用乙醯膽鹼酯酶抑制劑相關的運動障礙，提示可能是安全性訊號 |
| [25734590](https://pubmed.ncbi.nlm.nih.gov/25734590/) | 2015 | 系統性回顧 (Cochrane) | Cochrane Database Syst Rev | 膽鹼酯酶抑制劑用於較罕見的失智症 |
| [18938211](https://pubmed.ncbi.nlm.nih.gov/18938211/) | 2008 | 動物研究 | Neurosci Lett | Galantamine 在 3-硝基丙酸亨廷頓氏症模型中減少紋狀體退化 |
| [25850380](https://pubmed.ncbi.nlm.nih.gov/25850380/) | 2015 | 動物研究 | J Pharmacol Sci | 探討抗阿茲海默藥物與抗精神病藥對小鼠錐體外徑副作用的交互作用 |
| [20701827](https://pubmed.ncbi.nlm.nih.gov/20701827/) | 2011 | 動物研究 | Int J Neuropsychopharmacol | 附加 galantamine 對抗精神病藥活性與錐體外徑副作用的影響 |
| [24127392](https://pubmed.ncbi.nlm.nih.gov/24127392/) | 2014 | 藥物警戒研究 | Pharmacotherapy | 膽鹼酯酶抑制劑與 Pisa 症候群（一種肌張力不全）的關聯 |
| [16387998](https://pubmed.ncbi.nlm.nih.gov/16387998/) | 2005 | 病例報告 | J Neuropsychiatry Clin Neurosci | 路易氏體失智症患者由 donepezil 改用 galantamine 後出現異動症等併發症 |

整體而言，這些文獻方向不一，部分顯示膽鹼類藥物可能**誘發或加重**運動症狀，而非改善。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55292 | REMINYL PROLONGED RELEASE CAP 24MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-55293 | REMINYL PROLONGED RELEASE CAP 8MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-55294 | REMINYL PROLONGED RELEASE CAP 16MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-65459 | GALANTAMINE HYDROBROMIDE EXTENDED-RELEASE CAPSULES 16MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-65460 | GALANTAMINE HYDROBROMIDE EXTENDED-RELEASE CAPSULES 8MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分製劑。其餘包括 HK-65461、HK-67084、HK-67085、HK-67086。

<!-- review:begin hk-lic-20261201s-galantamine-1 -->

> **查核更正（2026-12-01）**：原文為「共 9 張有效的單一成分許可證，此處列出其中 5 張。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-galantamine-1 -->

---

<!-- review:begin hk-lf-20261225-galantamine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Galantamine 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | galantamine (as hydrobromide) | 9 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 3 |
| 註冊證持有商 | JOHNSON & JOHNSON (HONG KONG) LTD. | 3 |
| 製劑類別 | 單一成分 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-galantamine-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：家族性長 QT 症候群、肝衰竭、癲癇、慢性阻塞性肺病、腎臟疾病、肝臟疾病、膽囊疾病、消化性潰瘍、氣喘、膀胱頸阻塞、十二指腸潰瘍、房室傳導阻滯等。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - **重大 (Major)**：Bupropion
  - **中度 (Moderate)**：Famotidine、Ranitidine、Cimetidine、Atropine、Clarithromycin、Metronidazole、Dicyclomine、Hyoscyamine、Glycopyrronium、Trospium 等（多為抗膽鹼藥物或影響代謝的藥物）
- **與預測適應症相關的額外提醒**：膽鹼酯酶抑制劑可能加重帕金森症狀與顫抖，且有誘發肌張力不全的通報。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測適應症（心因性運動障礙）沒有任何臨床試驗或文獻，證據等級為 L5，僅憑模型分數不足以推進。
- 現有間接文獻顯示膽鹼酯酶抑制劑可能加重運動症狀，風險與效益方向不明。

**若要推進需要：**
- 補充詳細的作用機轉（MOA）資料。
- 取得香港仿單的警語、禁忌與核准適應症文字。
- 針對心因性運動障礙進行文獻與試驗檢索，或設計小型探索性研究。
- 若考慮遲發性運動異常方向，需先釐清 galantamine 專屬證據，而非僅依賴藥物類別層級的資料。
- 評估運動障礙族群中，膽鹼酯酶抑制劑是否可能惡化症狀的安全性風險。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: galantamine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=261889d3-41c8-4655-98f7-41317778e7a1) |
| 2026-12-01 | 「共 9 張有效單一成分，列 5 張」→「皆為單一成分」；其餘許可證號保留 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

