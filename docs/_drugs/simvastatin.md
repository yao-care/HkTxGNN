---
layout: default
title: Simvastatin
parent: 僅模型預測 (L5)
nav_order: 815
evidence_level: L5
indication_count: 5
monitor_inn: "SIMVASTATIN"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-15
description: "Simvastatin：預測新適應症為腦幹梗塞 (brain stem infarction)（證據等級 L5）。香港藥劑製品註冊：78 張（有效 70 張）"
---

# Simvastatin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Simvastatin: 腦幹梗塞 (brain stem infarction)
{: .text-alpha }

## 一句話總結

Simvastatin 是 HMG-CoA 還原酶抑制劑（他汀類）藥物，知識圖譜中記錄的原有關聯包括高脂血症、動脈粥樣硬化與腦血管疾病。
TxGNN 模型預測它可能對**腦幹梗塞 (Brain Stem Infarction)** 有效，但目前**沒有直接研究此疾病的臨床試驗或文獻**，僅有 1 篇間接相關的文獻，因此證據等級為 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 腦幹梗塞 (brain stem infarction) |
| TxGNN 預測分數 | 0.9941 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 70 張／共 78 張） |
| 許可證數 | 78 張（有效 70 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Simvastatin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Simvastatin 是一種前驅藥，給藥後會水解為其活性 β-羥基酸形式，即 simvastatin acid。Simvastatin acid 及其代謝物為 HMG-CoA 還原酶抑制劑；HMG-CoA 還原酶是將 HMG-CoA 轉化為甲羥戊酸（膽固醇的前驅物）的速率限制酶。」英文原文："Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol."（[DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9)，版本日期 2025-03-28；查閱日期 2026-11-19）。Simvastatin 屬於他汀類藥物，一般認為它透過抑制 HMG-CoA 還原酶降低膽固醇，並可能具有穩定斑塊、抗發炎及改善血管內皮功能等多效性作用。這些說明屬於藥物類別的一般知識，並非本報告所整理資料的直接內容。

知識圖譜中，Simvastatin 與中風、腦血管疾病、腦梗塞及動脈粥樣硬化有關聯記錄。腦幹梗塞是缺血性中風的一種亞型，因此模型給出高分在生物學上可以理解。

不過，唯一檢索到的文獻（PMID 27465579）研究的是阿魏酸鈉與正丁烯基苯酞合併骨髓基質細胞，並非 Simvastatin，與本預測僅間接相關。此預測目前主要來自模型推論，尚無直接證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [27465579](https://pubmed.ncbi.nlm.nih.gov/27465579/) | 2016 | 前臨床（間接相關） | Journal of Translational Medicine | 大鼠局部腦缺血模型中，阿魏酸鈉與正丁烯基苯酞合併骨髓基質細胞可促進血管新生與神經新生；未以 Simvastatin 為介入 |

<!-- review:begin hk-lt-20261225-simvastatin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Simvastatin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05613400](https://clinicaltrials.gov/study/NCT05613400) | Statin and Bone Health | Phase 4 | Unknown | 240 | Diabetes Centre, 2/F, Block L, Department of Medicine, Queen Mary Hospital | 2022-04-13 – 2025-06-30 |
| [NCT05072405](https://clinicaltrials.gov/study/NCT05072405) | The Interaction of Herbs and Statins | Phase 4 | Completed | 38 | Chinese University of Hong Kong | 2013-01-11 – 2021-08-28 |
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT00316095](https://clinicaltrials.gov/study/NCT00316095) | Combination of Telmisartan and Simvastatin in the Treatment of Hypertension and Hypercholesterolemia | Phase 3 | Completed | 1695 | Boehringer Ingelheim Investigational Site | 2006-04 – 2007-08 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-simvastatin-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出 5 張，許可證資料未提供核准適應症與劑型文字。

<!-- review:begin hk-lic-20261117-simvastatin-1 -->

> **查核更正（2026-11-24）**：原文為「資料顯示共有至少 20 張單一成分許可證，狀態皆為有效，但清單可能不完整。」。已更正：HK-60396 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-simvastatin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-34337 | ZOCOR TAB 10MG | 單一成分 | ORGANON HONG KONG LIMITED | 有效 |
| HK-58993 | SIMPLAQOR TAB 10MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-58991 | SIMPLAQOR TAB 40MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-51048 | SIMVASTATIN-TEVA TAB 20MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-51793 | APO-SIMVASTATIN TAB 40MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 78 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-simvastatin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Simvastatin 在資料中有 78 項註冊，其中 70 項仍在現行名單，8 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | simvastatin | 62 |
| 有效成分組合（註冊名單原文） | ezetimibe; simvastatin | 6 |
| 有效成分組合（註冊名單原文） | fenofibrate; simvastatin | 2 |
| 註冊證持有商 | TREASURE MOUNTAIN DEVELOPMENT CO LTD | 5 |
| 註冊證持有商 | ORGANON HONG KONG LIMITED | 5 |
| 註冊證持有商 | TRENTON-BOMA LTD | 5 |
| 註冊證持有商 | HIND WING CO LTD | 4 |
| 註冊證持有商 | AUROBINDO PHARMA LIMITED | 4 |
| 註冊證持有商 | 其餘 21 項 | 47 |
| 製劑類別 | 單一成分 | 62 |
| 製劑類別 | 複方 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 70 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-simvastatin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單文字）**：胰臟炎、肝臟疾病、膽囊疾病、血小板減少、肌病變、橫紋肌溶解症、痛風、糖尿病、糖尿病酮酸中毒、凝血疾病、急性冠心症等。
- **藥物交互作用**（共 100 筆，列出部分主要者）：
  - 重大：Amiodarone、Amlodipine、Fenofibrate
  - 中度：Paclitaxel、Nifedipine、Omeprazole、Zidovudine、Aprepitant 等

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 腦幹梗塞的預測沒有任何直接研究支持，僅有一篇間接相關的前臨床文獻，證據停留在模型預測層級（L5）。
- Simvastatin 在缺血性中風相關領域的分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據；這不等同於已證實對腦幹梗塞有額外療效，也不能視為已核准適應症。

**若要推進需要：**
- 檢索直接評估他汀類藥物於腦幹梗塞或後循環缺血性中風的臨床研究與觀察性資料
- 補充作用機轉資料與香港仿單的警語、禁忌與核准適應症
- 評估與現有中風二級預防用藥的重複性及藥物交互作用風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「資料顯示共有至少 20 張單一成分許可證，狀態皆為有效，但清單可能不完整。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 70 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

