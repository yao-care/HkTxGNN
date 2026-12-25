---
layout: default
title: Mitoxantrone
parent: 僅模型預測 (L5)
nav_order: 594
evidence_level: L5
indication_count: 7
monitor_inn: "MITOXANTRONE"
predicted_indications: ["upper aerodigestive tract neoplasm", "small cell lung carcinoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "head and neck cancer", "bladder exstrophy-epispadias-cloacal exstrophy complex"]
last_modified_at: 2026-11-24
description: "Mitoxantrone：預測新適應症為上呼吸消化道腫瘤（證據等級 L5）。原適應症：香港許可證未提供適應症文字"
---

# Mitoxantrone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Mitoxantrone：從急性骨髓性白血病到上呼吸消化道腫瘤
{: .text-alpha }

## 一句話總結

Mitoxantrone 是一種蒽二酮類抗腫瘤藥物，知識圖譜中記錄的原用途為急性骨髓性白血病及相關骨髓疾病。
TxGNN 模型預測它可能對**上呼吸消化道腫瘤 (Upper Aerodigestive Tract Neoplasm)** 有效。
目前**沒有直接以此疾病登記的臨床試驗**，文獻共 **20 篇**，多為藥動學報告、綜述與頭頸癌早期研究，因此證據仍屬模型預測階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未提供適應症文字；知識圖譜記錄的關聯為急性骨髓性白血病（非核准適應症） |
| 預測新適應症 | 上呼吸消化道腫瘤 |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

證據等級說明：引用的研究中，沒有任何一項直接研究「上呼吸消化道腫瘤」這個疾病本身。相關研究僅涉及鼻咽癌、唾液腺癌、頭頸癌等鄰近疾病，依規則定為 L5。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mitoxantrone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Mitoxantrone 是一種 DNA 反應性藥物，透過氫鍵嵌入去氧核糖核酸（DNA）中，造成交聯及股斷裂。Mitoxantrone 亦會干擾核糖核酸（RNA），且為拓撲異構酶 II 的強效抑制劑，該酵素負責解旋及修復受損的 DNA。」英文原文："Mitoxantrone, a DNA-reactive agent that intercalates into deoxyribonucleic acid (DNA) through hydrogen bonding, causes crosslinks and strand breaks. Mitoxantrone also interferes with ribonucleic acid (RNA) and is a potent inhibitor of topoisomerase II, an enzyme responsible for uncoiling and repairing damaged DNA."（[DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae)，版本日期 2026-09-01；查閱日期 2026-11-19）。根據文獻背景，Mitoxantrone 是拓樸異構酶 II 抑制劑與 DNA 嵌入劑，在多種實體腫瘤中具有細胞毒性活性，與蒽環類藥物機轉相近。

上呼吸消化道涵蓋口腔、咽、喉等部位，與頭頸部惡性腫瘤高度重疊。較早期的第二期試驗顯示 Mitoxantrone 對頭頸癌有一定活性，也曾與順鉑合用於唾液腺惡性腫瘤，因此機轉上推測可能適用。

不過，現有文獻多為藥動學、綜述與小型系列研究，並無針對此疾病標籤的試驗，TxGNN 分數僅為計算預測，不能視為療效證據。

---

## 臨床試驗證據

目前無以「上呼吸消化道腫瘤」登記的臨床試驗。

以下為鄰近疾病「頭頸癌」的試驗，僅供參考，不計入本疾病的證據等級：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05717764](https://clinicaltrials.gov/study/NCT05717764) | Phase 3 | 尚未招募 | 500 | 脂質體 Mitoxantrone 併用 Capecitabine 對比單用 Capecitabine，用於復發轉移性鼻咽癌；尚無結果 |
| [NCT04902027](https://clinicaltrials.gov/study/NCT04902027) | Phase 1 | 完成 | 45 | 脂質體 Mitoxantrone 用於復發/轉移性頭頸癌的單臂安全性與療效研究 |
| [NCT06472713](https://clinicaltrials.gov/study/NCT06472713) | Phase 2 | 招募中 | 32 | 脂質體 Mitoxantrone 併用 PD-1 阻斷劑用於復發/轉移性鼻咽癌 |
| [NCT06892431](https://clinicaltrials.gov/study/NCT06892431) | Phase 2 | 尚未招募 | 150 | JMT101 併用脂質體 Mitoxantrone，用於多線治療失敗的鼻咽癌 |
| [NCT07070479](https://clinicaltrials.gov/study/NCT07070479) | Phase 2 | 招募中 | 208 | 貝葉斯適應性試驗，比較四種方案（含脂質體 Mitoxantrone 加抗 PD-1），用於 PD-1 抗藥鼻咽癌 |
| [NCT07354698](https://clinicaltrials.gov/study/NCT07354698) | Phase 4 | 尚未招募 | 114 | 用於經口機器人甲狀腺癌手術的淋巴示蹤，屬影像輔助用途而非抗腫瘤治療 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [1735075](https://pubmed.ncbi.nlm.nih.gov/1735075/) | 1992 | 藥動學/藥效學研究 | Cancer | 15 位晚期鼻咽癌患者的 Mitoxantrone 藥動學分析 |
| [8418245](https://pubmed.ncbi.nlm.nih.gov/8418245/) | 1993 | Phase II | J Clin Oncol | 亞洲晚期鼻咽癌多中心第二期試驗，評估安全性與療效 |
| [12045460](https://pubmed.ncbi.nlm.nih.gov/12045460/) | 2002 | Phase II | Anti-Cancer Drugs | Mitoxantrone 加順鉑用於復發/轉移性唾液腺惡性腫瘤，共 14 人 |
| [1650529](https://pubmed.ncbi.nlm.nih.gov/1650529/) | 1991 | Phase II | Am J Clin Oncol | 19 位頭頸癌患者接受 Mitoxantrone，依白血球低點調整劑量 |
| [6511239](https://pubmed.ncbi.nlm.nih.gov/6511239/) | 1984 | Phase II | Invest New Drugs | 晚期頭頸癌每三週給藥的第二期試驗 |
| [8922205](https://pubmed.ncbi.nlm.nih.gov/8922205/) | 1996 | Phase II | Ann Oncol | EORTC 針對頭頸部腺樣囊性癌的第二期研究 |
| [3512224](https://pubmed.ncbi.nlm.nih.gov/3512224/) | 1986 | Review | Drug Intell Clin Pharm | 回顧 Mitoxantrone 藥理，指出對頭頸癌有部分活性 |
| [31324333](https://pubmed.ncbi.nlm.nih.gov/31324333/) | 2019 | 系統性回顧 | Bull Cancer | 頭頸部腺樣囊性癌的全身性治療回顧 |
| [36070368](https://pubmed.ncbi.nlm.nih.gov/36070368/) | 2022 | 前臨床 | Sci Transl Med | 頭頸鱗狀細胞癌病人來源細胞的藥物基因體研究 |
| [39472118](https://pubmed.ncbi.nlm.nih.gov/39472118/) | 2024 | 前瞻性對照研究 | 中華耳鼻咽喉頭頸外科雜誌 | Mitoxantrone 用於甲狀腺癌手術淋巴結示蹤，非抗腫瘤治療 |

---

<!-- review:begin hk-lt-20261225-mitoxantrone-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Mitoxantrone 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01828489](https://clinicaltrials.gov/study/NCT01828489) | Research Study for Treatment of Children and Adolescents With Acute Myeloid Leukaemia 0-18 Years | Phase 3 | Unknown | 300 | Dept of Paediatrics & Adolescent Medicine, Queen Mary Hospital, The University of Hong Kong | 2013-03 – 2023-03 |
| [NCT00562965](https://clinicaltrials.gov/study/NCT00562965) | Study Comparing Inotuzumab Ozogamicin In Combination With Rituximab Versus Defined Investigator's Choice In Follicular Non-Hodgkin's Lymphoma (NHL) | Phase 3 | Terminated | 29 | Prince of Wales Hospital · Queen Mary Hospital | 2007-11 – 2011-04 |
| [NCT02686593](https://clinicaltrials.gov/study/NCT02686593) | Clofarabine, Cytarabine and Mitoxantrone (CLAM) for Relapsed or Refractory AML | Phase 2 | Completed | 50 | The University of Hong Kong | 2016-02-01 – 2018-05-01 |
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Hong Kong Childrens Hospital | 2015-02-16 – 2024-06-28 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-mitoxantrone-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53817 | MITOXANTRON EBEWE INJ 2MG/ML | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-49349 | SANTRONE INJ 2MG/ML | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單一成分製劑。

<!-- review:begin hk-lic-20261201s-mitoxantrone-1 -->

> **查核更正（2026-12-01）**：原文為「兩張均為單一成分許可證，狀態有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-mitoxantrone-1 -->

---

<!-- review:begin hk-lf-20261225-mitoxantrone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mitoxantrone 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mitoxantrone (as hydrochloride) | 2 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mitoxantrone-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（蒽二酮類、拓樸異構酶 II 抑制劑） |
| 骨髓抑制風險 | 高。知識圖譜記錄的禁忌關聯包含嗜中性白血球低下、白血球低下、血小板低下、貧血；頭頸癌第二期試驗也依白血球低點調整劑量 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 全血球計數（含分類）、肝功能；因知識圖譜記錄心臟衰竭關聯，建議評估心臟功能 |
| 處置防護 | 請參考原廠仿單，並依細胞毒性藥物處置規範操作 |

---

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：肝衰竭、肝病、膽囊疾病、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血、大球性貧血、白血球低下、心臟衰竭、癲癇、感染性疾病（含黴菌感染、皮癬菌病）。
- **藥物交互作用**：共查得 100 筆，以下為較重要者：
  - 重大：Dolasetron
  - 中度：Clarithromycin、Eliglustat、Rolapitant
  - 輕度：Levofloxacin
  - 其餘多筆（如 Metformin、Omeprazole、Morphine 等）等級未明。

香港仿單的警語與禁忌尚未取得，詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究直接針對「上呼吸消化道腫瘤」，證據僅來自鼻咽癌、唾液腺癌與頭頸癌等鄰近疾病，為 L5。
- Mitoxantrone 骨髓抑制與心臟毒性風險高，且 TxGNN 分數僅為計算預測。
- 鄰近的頭頸癌試驗（尤其 NCT05717764 Phase 3）尚無結果。

**若要推進需要：**
- 明確界定目標族群（例如鼻咽癌或頭頸鱗癌），並取得直接研究該疾病的試驗結果。
- 追蹤 NCT05717764、NCT04902027 等脂質體製劑試驗的結果，並評估脂質體製劑與香港現有注射劑是否可類比。
- 取得香港仿單的警語、禁忌與核准適應症。
- 補充作用機轉資料，並制定血液學與心臟功能的監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae) |
| 2026-12-01 | 「兩張…狀態有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

