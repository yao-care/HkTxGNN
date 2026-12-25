---
layout: default
title: Glucagon
parent: 僅模型預測 (L5)
nav_order: 418
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "GLUCAGON"
predicted_indications: ["irritable bowel syndrome"]
description: "Glucagon：預測新適應症為腸躁症 (irritable bowel syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Glucagon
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

## Glucagon: 腸躁症 (irritable bowel syndrome)
{: .text-alpha }

## 一句話總結

GLUCAGON 是源自前升糖素 (proglucagon) 的胜肽類藥物。
TxGNN 模型預測它可能對**腸躁症 (irritable bowel syndrome)** 有效。
不過目前**沒有任何研究直接在腸躁症患者身上測試 glucagon**，已檢索到的 2 個臨床試驗與多篇文獻都是針對 GLP-1 及其受體促效劑（不同的藥物），因此證據等級為 **L5**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 腸躁症 (irritable bowel syndrome) |
| TxGNN 預測分數 | 0.9924 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Glucagon 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「升糖素透過活化肝臟升糖素受體而提高血糖濃度，從而刺激肝醣分解及肝臟釋放葡萄糖。升糖素須有肝臟肝醣儲存，方能產生抗低血糖作用。」英文原文："Glucagon increases blood glucose concentration by activating hepatic glucagon receptors, thereby stimulating glycogen breakdown and release of glucose from the liver. Hepatic stores of glycogen are necessary for glucagon to produce an antihypoglycemic effect."（[DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84)，版本日期 2020-09-16；查閱日期 2026-11-19）。根據已知資訊，glucagon 作用於升糖素受體，並已知可放鬆胃腸道平滑肌、降低腸道蠕動，機轉上可能與腸躁症中的腸道運動異常及腹痛有關。

已檢索到的研究多集中在 GLP-1 與 GLP-1 受體促效劑（如 ROSE-010）。這些藥物同樣源自前升糖素，會抑制胃、十二指腸與空腸的蠕動，也可能影響腸腦軸訊號與內臟痛覺。但它們在藥理上與 glucagon 不同，因此與 glucagon 的連結只是間接的，建立在相同的胜肽來源與可能的解痙作用上。

TxGNN 的高分是計算模型的預測結果，不能取代直接的臨床證據。

## 臨床試驗證據

以下試驗均未使用 glucagon，僅提供類別相近的間接參考。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01056107](https://clinicaltrials.gov/study/NCT01056107) | Phase 1/2 | 完成 | 52 | 以 GLP-1 類似物 ROSE-010 研究便秘型腸躁症女性患者的胃腸運動功能；族群相關，但藥物非 glucagon，摘要未提供療效結果 |
| [NCT02731664](https://clinicaltrials.gov/study/NCT02731664) | Phase 1 | 完成 | 12 | 比較天然 GLP-1 與類似物 ROSE-010 對餐後胃腸蠕動的抑制；非 IBS 患者，僅提供機轉間接支持 |

## 文獻證據

下列文獻皆未直接以 glucagon 治療腸躁症，多數討論 GLP-1 相關機轉或腸躁症一般治療。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [40134805](https://pubmed.ncbi.nlm.nih.gov/40134805/) | 2025 | 系統性回顧 | Front Endocrinol | 探討 GLP-1 受體促效劑對腸躁症的改善；GLP-1 與 ROSE-010 可抑制移行性運動複合波、降低腸道蠕動 |
| [35234561](https://pubmed.ncbi.nlm.nih.gov/35234561/) | 2022 | 探索性交叉分析 | Scand J Gastroenterol | ROSE-010 可能減輕腸躁症發作時的疼痛，並分析適合的亞群 |
| [40697433](https://pubmed.ncbi.nlm.nih.gov/40697433/) | 2025 | 世代研究 | Ann Gastroenterol | 描述腸躁症患者使用 GLP-1 受體促效劑的處方與停藥模式 |
| [30444291](https://pubmed.ncbi.nlm.nih.gov/30444291/) | 2019 | 回顧 | Exp Physiol | 探討 L 細胞分泌的 GLP-1 在腸躁症病理生理中的可能角色 |
| [25427821](https://pubmed.ncbi.nlm.nih.gov/25427821/) | 2015 | Review | Adv Exp Med Biol | 討論霧化 GLP-1 用於糖尿病與腸躁症的可能性 |
| [26765585](https://pubmed.ncbi.nlm.nih.gov/26765585/) | 2016 | Review | Expert Opin Investig Drugs | 回顧便秘型腸躁症的新興研究藥物 |

<!-- review:begin hk-lt-20261225-glucagon-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Glucagon 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06807970](https://clinicaltrials.gov/study/NCT06807970) | Optimization of Obesity for Total Knee Replacement With Glucagon-like Peptide-1 Receptor Agonist | Early Phase 1 | Active Not Recruiting | 54 | Queen Mary Hospital | 2025-09-01 – 2028-07-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-glucagon-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-41845 | GLUCAGEN HYPOKIT FOR INJ 1MG/ML | 單一成分 | NOVO NORDISK HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-glucagon-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Glucagon 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | glucagon (as hydrochloride) | 1 |
| 註冊證持有商 | NOVO NORDISK HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-glucagon-1 -->

## 安全性考量

- **藥物交互作用**：已查得 25 筆交互作用紀錄，列出的皆為輕微 (Minor) 等級，主要涉及 beta 阻斷劑（如 atenolol、metoprolol、propranolol、carvedilol、bisoprolol 等）與 warfarin。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究直接在腸躁症中測試 glucagon，現有證據都來自 GLP-1 及其促效劑這類不同藥物，證據等級為 L5。
- TxGNN 分數雖高（0.9924），但屬模型預測，且作用機轉資料與仿單安全性資料皆不完整。

**若要推進需要：**
- 取得 glucagon 的詳細作用機轉資料，釐清與 GLP-1 的差異
- 設計或尋找直接以 glucagon 治療腸躁症的臨床研究（例如針對腹痛或痙攣發作的小型概念驗證試驗）
- 取得香港原廠仿單，完成警語與禁忌症審查
- 評估給藥途徑與劑型是否適合腸躁症的使用情境

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

