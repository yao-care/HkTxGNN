---
layout: default
title: Hydroxyurea
parent: 僅模型預測 (L5)
nav_order: 448
evidence_level: L5
indication_count: 6
monitor_inn: "HYDROXYUREA"
predicted_indications: ["female breast carcinoma", "sickle cell-hemoglobin E disease syndrome", "cervical adenosarcoma", "colon mucinous adenocarcinoma", "rectum mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Hydroxyurea：預測新適應症為女性乳癌 (female breast carcinoma)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Hydroxyurea
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Hydroxyurea: 女性乳癌 (female breast carcinoma)
{: .text-alpha }

## 一句話總結

Hydroxyurea 是一種核糖核苷酸還原酶抑制劑，屬於抗代謝類細胞毒性藥物。
TxGNN 模型預測它可能對**女性乳癌 (female breast carcinoma)** 有效，
目前**沒有登記的臨床試驗**，僅有數篇以前臨床研究為主的文獻，直接的臨床療效證據不足。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 女性乳癌 (female breast carcinoma) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Hydroxyurea 抑制核糖核苷酸還原酶，使去氧核糖核苷酸（dNTP）庫耗竭，造成 DNA 複製壓力。根據美國 FDA 核准的 Hydroxyurea 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Hydroxyurea 產生其細胞毒性及細胞減量作用的確切機轉尚不清楚。然而，多項研究支持以下假說：hydroxyurea 作為核糖核苷酸還原酶抑制劑，可立即抑制 DNA 合成，而不干擾核糖核酸或蛋白質的合成。」英文原文："The precise mechanism by which hydroxyurea produces its cytotoxic and cytoreductive effects is not known. However, various studies support the hypothesis that hydroxyurea causes an immediate inhibition of DNA synthesis by acting as a ribonucleotide reductase inhibitor, without interfering with the synthesis of ribonucleic acid or of protein."（[DailyMed: Xromi (hydroxyurea) prescribing information, Nova Laboratories, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b37d336-86da-4363-aef1-34a7d3ba973b)，版本日期 2026-02-02；查閱日期 2026-11-19）。

部分前臨床研究（如 EYA4 與複製壓力迴避、RPA2 過度磷酸化、ATR 抑制劑在乳癌與卵巢癌細胞株的研究）顯示，乳癌細胞對複製壓力的敏感性可能與 hydroxyurea 的作用方向相關。例如丙戊酸可透過抑制 RPA2 介導的 DNA 修復，使乳癌細胞對 hydroxyurea 更敏感。

不過，這些研究多以 hydroxyurea 作為誘發複製壓力的工具，並非直接評估其治療乳癌的療效。臨床文獻僅有 1991–1992 年混合腫瘤類型的 Phase 1 合併化療研究，以及電腦模擬的脂質結合物設計。因此此預測在機轉上合理，但缺乏乳癌的直接研究支持，證據等級依規則定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻無一直接評估 hydroxyurea 單獨治療乳癌的臨床療效。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [1733549](https://pubmed.ncbi.nlm.nih.gov/1733549/) | 1992 | Phase 1 | Cancer Chemother Pharmacol | 5-FU、leucovorin、hydroxyurea 加遞增劑量順鉑併放射治療，用於晚期實體腫瘤的劑量探索（混合腫瘤） |
| [1957839](https://pubmed.ncbi.nlm.nih.gov/1957839/) | 1991 | Phase 1 | Am J Clin Oncol | allopurinol、5-FU、leucovorin 後接 hydroxyurea，納入晚期大腸直腸、胰臟、胃及乳癌患者 |
| [30159181](https://pubmed.ncbi.nlm.nih.gov/30159181/) | 2018 | 病例報告 | Case Rep Hematol | 乳癌合併原發性血小板增多症的治療挑戰 |
| [38211596](https://pubmed.ncbi.nlm.nih.gov/38211596/) | 2024 | 電腦模擬 | Drug Res | 設計 hydroxyurea 脂質結合物，以 PI3K/AKT/mTOR 路徑為目標，改善其親水性限制 |
| [28837865](https://pubmed.ncbi.nlm.nih.gov/28837865/) | 2017 | 前臨床 | DNA Repair | 丙戊酸透過抑制 RPA2 過度磷酸化的 DNA 修復路徑，使乳癌細胞對 hydroxyurea 敏感 |
| [32795962](https://pubmed.ncbi.nlm.nih.gov/32795962/) | 2020 | 前臨床 | DNA Repair | 2-hexyl-4-pentynoic acid 影響 RPA2 過度磷酸化，可能作為乳癌治療候選 |
| [21730979](https://pubmed.ncbi.nlm.nih.gov/21730979/) | 2011 | 前臨床 | Br J Cancer | ATR 抑制劑 NU6027 在乳癌與卵巢癌細胞株的評估，hydroxyurea 作為複製壓力工具 |
| [25814515](https://pubmed.ncbi.nlm.nih.gov/25814515/) | 2015 | 前臨床 | Mol Pharmacol | 新型核糖核苷酸還原酶抑制劑 COH29 抑制 BRCA1 缺陷乳癌細胞的 DNA 修復 |
| [37777742](https://pubmed.ncbi.nlm.nih.gov/37777742/) | 2023 | 前臨床 | Mol Cancer | EYA4 透過避免複製壓力促進乳癌進展與轉移 |
| [27634334](https://pubmed.ncbi.nlm.nih.gov/27634334/) | 2016 | 前臨床 | Genome Biol | DNA 複製壓力介導乳癌中 APOBEC3 家族的突變 |

<!-- review:begin hk-lt-20261225-hydroxyurea-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Hydroxyurea 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06456346](https://clinicaltrials.gov/study/NCT06456346) | Bomedemstat vs Hydroxyurea for Essential Thrombocythemia (MK-3543-007) | Phase 3 | Active Not Recruiting | 300 | Queen Mary Hospital ( Site 0221) | 2024-07-16 – 2028-03-25 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-hydroxyurea-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-52895 | APO-HYDROXYUREA CAP 500MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-66544 | HYDROXYUREA MEDAC CAPSULES 500MG | 單一成分 | HONBASE TRADING LIMITED | 有效 |
| HK-67918 | HYDROXYCARBAMIDE TEVA CAPSULES 500MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-67191 | HYDROXYCARBAMIDE SANDOZ CAPSULES 500MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-66629 | HYDROXYUREA CAPSULES 500MG | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-hydroxyurea-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Hydroxyurea 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | hydroxyurea | 5 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | HONBASE TRADING LIMITED | 1 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-hydroxyurea-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（抗代謝類，核糖核苷酸還原酶抑制劑） |
| 骨髓抑制風險 | 高（本地資料未提供詳細描述；已知為主要劑量限制毒性） |
| 致吐性分級 | 低 |
| 監測項目 | 全血球計數（含分類）、腎功能、肝功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

具體警語與注意事項請參考原廠仿單。

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆潛在交互作用，列出的項目包括 levofloxacin（輕微），以及 doxycycline、amphotericin B、hydrocortisone、famotidine、acetylsalicylic acid、pantoprazole、metformin、omeprazole、simvastatin、prednisone 等（嚴重度分級未明）。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
TxGNN 分數雖高（0.9997），但沒有任何臨床試驗，也沒有直接研究 hydroxyurea 治療乳癌的文獻，現有資料僅限前臨床與老舊的混合腫瘤 Phase 1 研究，因此證據等級為 L5。

**若要推進需要：**
- 取得乳癌的直接臨床證據（例如單藥或合併療法的 Phase 2 試驗）
- 釐清作用機轉，並評估與 DNA 修復抑制劑（如 ATR 抑制劑）合併的前臨床可行性
- 取得香港原廠仿單，確認核准適應症、警語與禁忌症
- 制定骨髓抑制的血液學監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xromi (hydroxyurea) prescribing information, Nova Laboratories, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b37d336-86da-4363-aef1-34a7d3ba973b) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

