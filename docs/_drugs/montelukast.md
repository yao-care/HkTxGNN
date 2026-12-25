---
layout: default
title: Montelukast
parent: 高證據等級 (L1-L2)
nav_order: 597
evidence_level: L2
indication_count: 2
last_modified_at: 2026-12-15
monitor_inn: "MONTELUKAST"
predicted_indications: ["bronchitis", "atopic eczema"]
description: "Montelukast：預測新適應症為支氣管炎 (bronchitis)（證據等級 L2）。香港藥劑製品註冊：57 張（有效 53 張）"
---

# Montelukast
{: .fs-9 }

證據等級: **L2** | 預測適應症: **2** 個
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

## Montelukast: 支氣管炎 (bronchitis)
{: .text-alpha }

## 一句話總結

Montelukast 是一種白三烯受體拮抗劑，目前在香港有多張單方製劑許可證。
TxGNN 模型預測它可能對**支氣管炎 (bronchitis)** 有效，
目前有 **18 個臨床試驗**和 **20 篇文獻**與此方向相關，其中部分為小型對照試驗，證據等級為 **L2**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 支氣管炎 (bronchitis) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 53 張／共 57 張） |
| 許可證數 | 57 張（有效 53 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Montelukast 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「半胱胺醯白三烯（LTC 4、LTD 4、LTE 4）是花生四烯酸代謝的產物，由包括肥大細胞及嗜酸性白血球在內的多種細胞釋放。這些類二十烷酸會與半胱胺醯白三烯（CysLT）受體結合。[…] Montelukast 是一種口服活性化合物，能以高親和力及高選擇性與 CysLT 1 受體結合（優先於其他在藥理學上重要的呼吸道受體，例如前列腺素類受體、膽鹼受體或 β 腎上腺素受體）。」英文原文："The cysteinyl leukotrienes (LTC 4, LTD 4, LTE 4 ) are products of arachidonic acid metabolism and are released from various cells, including mast cells and eosinophils. These eicosanoids bind to cysteinyl leukotriene (CysLT) receptors. […] Montelukast is an orally active compound that binds with high affinity and selectivity to the CysLT 1 receptor (in preference to other pharmacologically important airway receptors, such as the prostanoid, cholinergic, or β-adrenergic receptor)."（[DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842)，版本日期 2025-04-30；查閱日期 2026-11-19）。根據已知資訊，montelukast 屬於白三烯受體拮抗劑類別，已有多個單方製劑在香港上市，機轉上可能適用於支氣管炎。

文獻指出，白三烯類介質（cysteinyl leukotrienes）參與呼吸道發炎反應，包括病毒感染引起的細支氣管炎與嗜酸性球性支氣管炎。因此，阻斷白三烯受體在機轉上有其合理性。

不過需要留意，臨床證據並不一致。針對嬰幼兒細支氣管炎，Cochrane 系統性回顧（PMID 25773054）討論了白三烯抑制劑的角色，而大型 Phase 3 試驗（NCT00076973）針對 RSV 細支氣管炎進行評估。證據較明確支持的方向是非氣喘性嗜酸性球性支氣管炎的輔助治療，以及兒童反覆阻塞性支氣管炎。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01121016](https://clinicaltrials.gov/study/NCT01121016) | Phase 4 | 未知 | 63 | 隨機雙盲試驗：在吸入型 budesonide 上加用 montelukast，治療非氣喘性嗜酸性球性支氣管炎引起的咳嗽 |
| [NCT04613180](https://clinicaltrials.gov/study/NCT04613180) | Phase 4 | 未知 | 100 | 評估 montelukast 對兒童反覆阻塞性支氣管炎的治療與預防效果 |
| [NCT00076973](https://clinicaltrials.gov/study/NCT00076973) | Phase 3 | 完成 | 1125 | 3–24 個月兒童 RSV 細支氣管炎呼吸道症狀，比較兩種劑量與安慰劑 |
| [NCT00524693](https://clinicaltrials.gov/study/NCT00524693) | N/A | 完成 | 51 | 雙盲安慰劑對照：急性 RSV 細支氣管炎的臨床進展與細胞激素 |
| [NCT00863317](https://clinicaltrials.gov/study/NCT00863317) | N/A | 完成 | 141 | 雙盲安慰劑對照：每日 montelukast 對首次細支氣管炎病程的影響 |
| [NCT01370187](https://clinicaltrials.gov/study/NCT01370187) | N/A | 完成 | 146 | 3–12 個月嬰兒急性細支氣管炎及後續病毒誘發喘鳴 |
| [NCT00656058](https://clinicaltrials.gov/study/NCT00656058) | Phase 2 | 完成 | 25 | 幹細胞移植後閉塞性細支氣管炎的 montelukast 治療 |
| [NCT01211509](https://clinicaltrials.gov/study/NCT01211509) | Phase 4 | 完成 | 30 | 肺移植後閉塞性細支氣管炎症候群的雙盲安慰劑對照試驗 |
| [NCT01307462](https://clinicaltrials.gov/study/NCT01307462) | Phase 2 | 完成 | 36 | Fluticasone、azithromycin 與 montelukast 合併治療移植後閉塞性細支氣管炎 |
| [NCT00394160](https://clinicaltrials.gov/study/NCT00394160) | Phase 2 | 完成 | 12 | 1–3 個月細支氣管炎嬰兒的初步安全性與血漿濃度 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25773054](https://pubmed.ncbi.nlm.nih.gov/25773054/) | 2015 | 系統性回顧 (Cochrane) | Cochrane Database Syst Rev | 評估白三烯抑制劑用於嬰幼兒細支氣管炎 |
| [24118637](https://pubmed.ncbi.nlm.nih.gov/24118637/) | 2014 | 系統性回顧 | Pediatr Allergy Immunol | 評估 montelukast 預防細支氣管炎後喘鳴的效果 |
| [25563311](https://pubmed.ncbi.nlm.nih.gov/25563311/) | 2015 | 臨床研究 | Chin Med J | Montelukast 加 budesonide 用於非氣喘性嗜酸性球性支氣管炎，探討對氣道發炎、咳嗽與生活品質的加成效果 |
| [38504551](https://pubmed.ncbi.nlm.nih.gov/38504551/) | 2024 | 回顧 | Ther Adv Respir Dis | 回顧 montelukast 於移植後閉塞性細支氣管炎症候群的治療潛力與可能機轉 |
| [29704475](https://pubmed.ncbi.nlm.nih.gov/29704475/) | 2018 | 專家小組報告 | Chest | 兒童急性病毒性細支氣管炎後慢性咳嗽的系統性回顧 |
| [28662986](https://pubmed.ncbi.nlm.nih.gov/28662986/) | 2017 | 系統性回顧 | J Heart Lung Transplant | 肺移植後慢性同種異體移植肺功能障礙的治療選項 |
| [28545478](https://pubmed.ncbi.nlm.nih.gov/28545478/) | 2017 | 動物實驗 | J Cardiothorac Surg | 大鼠移植相關閉塞性細支氣管炎中 LTB4 與 montelukast 的角色 |
| [14766663](https://pubmed.ncbi.nlm.nih.gov/14766663/) | 2004 | 評論 | Am J Respir Crit Care Med | Montelukast 於 RSV 細支氣管炎的評論 |
| [24222284](https://pubmed.ncbi.nlm.nih.gov/24222284/) | 2013 | 回顧 | Indian Pediatr | 細支氣管炎處置的最新進展 |
| [40702225](https://pubmed.ncbi.nlm.nih.gov/40702225/) | 2025 | 回顧 | Lung | 肥大細胞調控嗜酸性球性支氣管炎相關咳嗽過敏的證據 |

<!-- review:begin hk-lt-20261225-montelukast-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Montelukast 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04762472](https://clinicaltrials.gov/study/NCT04762472) | Air Pollution (PM2.5) on Accelerated Atherosclerosis: A Montelukast Interventional Study in Modernizing China | Phase 4 | Unknown | 200 | The Chinese University of Hong Kong, Department of Medicine & Therapeutics | 2023-09 – 2025-12-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-montelukast-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出 5 張：

<!-- review:begin hk-lic-20261117-montelukast-1 -->

> **查核更正（2026-11-24）**：原文為「目前香港有至少 20 張有效的單方製劑許可證（資料可能不完整），」。已更正：HK-67077 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對；2026-11-24 依 2026-11-23 的註冊名單更新：HK-64807 ASMAX CHEWABLE TABLETS 4MG 已不在現行名單）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk）](https://www.drugoffice.gov.hk/eps/do/en/doc/DrugList.xml)。

<!-- review:end hk-lic-20261117-montelukast-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67558 | OXAIR CHEWABLE TABLETS 5MG | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-67154 | MONTELUCASTE FARMOZ TABLETS 10MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-68873 | MONTRIN CHEWABLE TABLETS 5MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-61366 | PMS-MONTELUKAST CHEWABLE TAB 4MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-64808 | ASMAX CHEWABLE TABLETS 5MG | 單一成分 | LSB (HK) LIMITED | 有效 |

上表列出其中 5 張（共 57 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-montelukast-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Montelukast 在資料中有 57 項註冊，其中 53 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | montelukast (as sodium) | 53 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 6 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 5 |
| 註冊證持有商 | TRENTON-BOMA LTD | 4 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 4 |
| 註冊證持有商 | ORGANON HONG KONG LIMITED | 4 |
| 註冊證持有商 | 其餘 16 項 | 30 |
| 製劑類別 | 單一成分 | 53 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 53 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-montelukast-1 -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，中度等級包括 Dexamethasone、Metronidazole、Miconazole、Nateglinide、Nitisinone、Troglitazone。其餘多數等級未明。

其他警語與禁忌資訊請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
針對非氣喘性嗜酸性球性支氣管炎與兒童反覆阻塞性支氣管炎，已有小型對照試驗，因此證據等級為 L2。但嬰幼兒細支氣管炎的結果並不一致，且多數試驗規模小或結果尚待確認，宜審慎推進。

**若要推進需要：**
- 取得完整的作用機轉資料
- 取得香港原廠仿單的警語與禁忌資料
- 確認各試驗的實際結果與效果量，並釐清支氣管炎的目標族群（兒童或成人、感染性或嗜酸性球性）
- 設計針對明確亞型的隨機對照試驗，並建立安全性監測計畫

---

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前香港有至少 20 張有效的單方製劑許可證（資料可能不完整），」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk）](https://www.drugoffice.gov.hk/eps/do/en/doc/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 53 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

