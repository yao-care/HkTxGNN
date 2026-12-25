---
layout: default
title: Aprepitant
parent: 僅模型預測 (L5)
nav_order: 69
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Aprepitant：預測新適應症為腎因性抗利尿不適當症候群 (nephrogenic syndrome of inappropriate antidiuresis)（證據等級 L5）。原適應症：香港許可證資料未載明核准適應症"
monitor_inn: "APREPITANT"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "hypertrichosis (disease)", "pulmonary hypertension", "leprosy", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "kyphoscoliotic heart disease", "syndrome with a Dandy-Walker malformation as major feature", "subarachnoid hemorrhage (disease)", "isolated genetic hair shaft abnormality"]
---

# Aprepitant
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

## Aprepitant：從化療相關噁心嘔吐到腎因性抗利尿不適當症候群
{: .text-alpha }

## 一句話總結

Aprepitant 是一種 NK1 受體拮抗劑；香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型預測它可能對**腎因性抗利尿不適當症候群 (nephrogenic syndrome of inappropriate antidiuresis)** 有效，但目前**沒有任何臨床試驗或相關文獻**支持，僅屬模型預測。

<!-- review:begin hk-lic-20261201s-aprepitant-1 -->

> **查核更正（2026-12-01）**：原文為「Aprepitant 是一種 NK1 受體拮抗劑，在香港已有 7 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-aprepitant-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症 |
| 預測新適應症 | 腎因性抗利尿不適當症候群 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Aprepitant 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Aprepitant 為人類 P 物質/神經激肽 1（NK 1 ）受體的選擇性高親和力拮抗劑。Aprepitant 對血清素（5-HT 3 ）、多巴胺及皮質類固醇受體的親和力極低或無親和力。動物模式顯示，aprepitant 可經由中樞作用，抑制細胞毒性化療藥物（如 cisplatin）所引起的嘔吐。」英文原文："Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK 1 ) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors. Aprepitant has been shown in animal models to inhibit emesis induced by cytotoxic chemotherapeutic agents, such as cisplatin, via central actions."（[DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4)，版本日期 2026-04-01；查閱日期 2026-11-19）。已知 Aprepitant 屬於 NK1（Substance P）受體拮抗劑。NK1／Substance P 訊號與中樞神經系統的血管加壓素調節及水分平衡可能有關，因此在理論上存在連結。

不過，腎因性 SIADH 的成因是腎臟 V2 受體（AVPR2）功能獲得性突變，作用點在血管加壓素釋放的下游。中樞 NK1 拮抗不太可能矯正受體層級的缺陷，所以機轉上的合理性有限。高分預測目前只是模型輸出，沒有實證支持。

其他排名前 10 的預測（如多毛症、肺高壓、麻風、蛛網膜下腔出血等）同樣沒有臨床試驗支持，多數也缺乏合理機轉；這些分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。肺高壓項下唯一連結的文獻（PMID 28261651）是 pazopanib 合併 cisplatin 的 Phase I 試驗，與 aprepitant 及肺高壓無關，應視為誤配，不提高證據等級。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-aprepitant-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Aprepitant 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03079219](https://clinicaltrials.gov/study/NCT03079219) | Olanzapine for the Prevention of Chemotherapy-Induced Nausea and Vomiting in Chinese Breast Cancer Patients | Phase 3 | Completed | 120 | Department of Clinical Oncology, Prince of Wales Hospital | 2017-03-23 – 2021-03-01 |
| [NCT00169572](https://clinicaltrials.gov/study/NCT00169572) | Study for The Prevention Of Nausea in Cancer Patients Receiving Highly Emetogenic Cisplatin Based Chemotherapy | Phase 2 | Completed | 492 | GSK Investigational Site | 2005-02 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-aprepitant-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-52425 | EMEND CAP 80MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-52424 | EMEND TRI-PACK CAP | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-67479 | ATANTO TRI-PACK CAPSULES 125MG AND 80MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-68461 | APREPITANT STADA CAPSULES 125MG AND 80MG | 單一成分 | STADA PHARMACEUTICALS (ASIA) LIMITED | 有效 |
| HK-67467 | EMEGON TRI-PACK CAPSULES 125MG AND 80MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-aprepitant-2 -->

> **查核更正（2026-12-01）**：原文為「（共 7 張有效許可證，以上列出 5 張。）」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-aprepitant-2 -->

---

<!-- review:begin hk-lf-20261225-aprepitant-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Aprepitant 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | aprepitant | 7 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 3 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 1 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-aprepitant-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：肝衰竭（liver failure）。此為知識圖譜中的藥物－疾病禁忌關聯，並非仿單文字。
- **藥物交互作用**：共查得 100 筆，其中較重要的包括：
  - 重度（Major）：Fentanyl、Alfentanil、Acalabrutinib
  - 中度（Moderate）：Paclitaxel、Abemaciclib、Nifedipine、Ibuprofen、Hydrocortisone、Fluvoxamine、Gefitinib 等

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或相關文獻，證據等級僅 L5。
- 腎因性 SIADH 的病因在腎臟 V2 受體，與 NK1 拮抗的作用位置不吻合。

**若要推進需要：**
- 取得 Aprepitant 完整的作用機轉資料，並釐清 NK1 訊號與 AVPR2 病理之間是否有可驗證的連結
- 進行前臨床或機轉研究，驗證 NK1 拮抗對水分平衡的作用
- 補齊香港仿單的核准適應症、警語與禁忌症
- 若後續出現其他支持證據，再重新評估排名較前的其他預測適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4) |
| 2026-12-01 | 「已有 7 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「（共 7 張有效，列 5 張）」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

