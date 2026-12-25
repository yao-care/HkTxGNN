---
layout: default
title: Atorvastatin
parent: 高證據等級 (L1-L2)
nav_order: 81
evidence_level: L2
indication_count: 4
monitor_inn: "ATORVASTATIN"
predicted_indications: ["HIV infectious disease", "brain stem infarction", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Atorvastatin：預測新適應症為HIV 感染 (HIV infectious disease)（證據等級 L2）。香港藥劑製品註冊：94 張（有效 93 張）"
---

# Atorvastatin
{: .fs-9 }

證據等級: **L2** | 預測適應症: **4** 個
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

## Atorvastatin：HMG-CoA 還原酶抑制劑（statin 類降血脂藥） → HIV 感染 (HIV infectious disease)
{: .text-alpha }

## 一句話總結

Atorvastatin 是 statin 類降血脂藥。TxGNN 模型預測它可能對 **HIV 感染 (HIV infectious disease)** 有效。目前資料中有 **14 個臨床試驗**和 **20 篇文獻**與此方向相關，但多數為小型試驗，且 atorvastatin 對 HIV 病毒本身的抗病毒療效尚未確立。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | HIV 感染 (HIV infectious disease) |
| TxGNN 預測分數 | 0.9931 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 93 張／共 94 張） |
| 許可證數 | 94 張（有效 93 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atorvastatin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「LIPITOR為HMG-CoA還原酶的選擇性、競爭性抑制劑；HMG-CoA還原酶為將3-羥基-3-甲基戊二醯輔酶A轉化為甲羥戊酸的速率限制酵素，而甲羥戊酸為包括膽固醇在內之固醇類的前驅物。在動物模型中，LIPITOR透過抑制肝臟中的HMG-CoA還原酶及膽固醇合成，並增加細胞表面肝臟LDL受體的數量以加強LDL的攝取及分解代謝，從而降低血漿膽固醇及脂蛋白濃度；LIPITOR亦可減少LDL的生成及LDL顆粒的數量。」英文原文："LIPITOR is a selective, competitive inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A to mevalonate, a precursor of sterols, including cholesterol. In animal models, LIPITOR lowers plasma cholesterol and lipoprotein levels by inhibiting HMG-CoA reductase and cholesterol synthesis in the liver and by increasing the number of hepatic LDL receptors on the cell surface to enhance uptake and catabolism of LDL; LIPITOR also reduces LDL production and the number of LDL particles."（[DailyMed: Lipitor (atorvastatin calcium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a60cc18b-0631-4cf0-b021-9f52224ece65)，版本日期 2024-04-15；查閱日期 2026-11-19）。Atorvastatin 屬於 statin 類，一般認為透過抑制 HMG-CoA 還原酶來降低 LDL 膽固醇。

在 HIV 患者中，蛋白酶抑制劑（PI）常造成血脂異常，心血管風險也較高。Statin 可降低 LDL-C，處理這類血脂問題。此外，statin 具有多效性的抗發炎作用，可能降低單核球/巨噬細胞活化與免疫活化，對慢性 HIV 發炎可能有益。不過，對 HIV 病毒本身的抗病毒效果並未被證實。

需特別注意：atorvastatin 經 CYP3A4 代謝，與 PI 及藥物增效劑併用時暴露量會上升，需要限制劑量。

## 臨床試驗證據

以下依相關性挑選 10 個試驗（另有數個為藥物動力學交互作用或非 atorvastatin 為主的試驗，未列出）。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03037372](https://clinicaltrials.gov/study/NCT03037372) | Phase 3 | 未知 | 320 | 比較 atorvastatin 與 rosuvastatin 作為 ART 輔助治療，對免疫活化、發炎與免疫老化的影響 |
| [NCT01766076](https://clinicaltrials.gov/study/NCT01766076) | Phase 3 | 完成 | 30 | 隨機試驗，atorvastatin 輔助治療 ART 後 CD4 恢復不佳者的免疫活化 |
| [NCT00367458](https://clinicaltrials.gov/study/NCT00367458) | Phase 2 | 完成 | 24 | 安慰劑對照，未接受 ART 的 HIV 患者，評估病毒量與免疫活化指標 |
| [NCT02081638](https://clinicaltrials.gov/study/NCT02081638) | Phase 2 | 完成 | 53 | Statin 對比阿斯匹靈，用於 elite controller 與 ART 治療的 HIV 患者 |
| [NCT00663234](https://clinicaltrials.gov/study/NCT00663234) | Phase 1/2 | 提前終止 | 28 | HIV 感染兒童與青少年 PI 相關 LDL 升高的安全性與療效 |
| [NCT01600170](https://clinicaltrials.gov/study/NCT01600170) | Phase 4 | 完成 | 11 | Statin 調節單核球/巨噬細胞活化，用於 HIV 相關神經認知障礙 |
| [NCT00965185](https://clinicaltrials.gov/study/NCT00965185) | NA | 完成 | 40 | Statin 改善 HIV 患者的斑塊發炎與動脈粥狀硬化 |
| [NCT01263938](https://clinicaltrials.gov/study/NCT01263938) | Phase 4 | 完成 | 5 | 先導研究，atorvastatin 對單核球活化的影響，樣本過小 |
| [NCT00355251](https://clinicaltrials.gov/study/NCT00355251) | Phase 4 | 提前終止 | 5 | 抗病毒治療中斷前使用 atorvastatin 對病毒複製的影響，樣本過小 |
| [NCT00017758](https://clinicaltrials.gov/study/NCT00017758) | Phase 1 | 完成 | 56 | Efavirenz 與 nelfinavir 對 statin 藥物動力學的影響（僅交互作用資料） |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37450602](https://pubmed.ncbi.nlm.nih.gov/37450602/) | 2023 | RCT | AIDS | 開放標籤隨機試驗，比較 atorvastatin 與阿斯匹靈用於 elite controller 及 ART 治療者 |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | 隨機試驗 | Current HIV Research | 比較 rosuvastatin、pravastatin、atorvastatin 治療 PI 相關高膽固醇血症 |
| [26851703](https://pubmed.ncbi.nlm.nih.gov/26851703/) | 2016 | 統合分析 | European Heart Journal | 18 項研究、736 位 HIV 陽性患者，比較各 statin 於一級預防的安全性與療效 |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | 系統性回顧 | American Journal of Cardiology | 回顧 statin 用於 HIV 感染者的效益 |
| [29770749](https://pubmed.ncbi.nlm.nih.gov/29770749/) | 2018 | 世代研究 | HIV Clinical Trials | Rosuvastatin 與 atorvastatin 在 HIV 合併慢性腎病與高血脂患者中保留腎功能 |
| [29804227](https://pubmed.ncbi.nlm.nih.gov/29804227/) | 2018 | 回顧 | Current Infectious Disease Reports | 整理 statin 在 HIV 感染族群的效益與風險 |
| [26658651](https://pubmed.ncbi.nlm.nih.gov/26658651/) | 2016 | 回顧 | Current Opinion in Infectious Diseases | 評估 statin 降低 HIV 患者心血管風險的證據 |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | 回顧 | American Journal of Cardiovascular Drugs | statin 與 HIV 藥物交互作用的管理建議 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | 回顧 | Clinical Pharmacokinetics | Statin 與抗病毒蛋白酶抑制劑的交互作用 |
| [41774493](https://pubmed.ncbi.nlm.nih.gov/41774493/) | 2026 | 前臨床 | JCI Insight | 小鼠模型中，atorvastatin 透過阻斷血小板 TGF-β1 訊號，抑制 HIV/抗病毒藥物引起的心臟纖維化 |

<!-- review:begin hk-lt-20261225-atorvastatin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Atorvastatin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT00143234](https://clinicaltrials.gov/study/NCT00143234) | Amlodipine/Atorvastatin Combination to Reduce the Health Risk of High Blood Pressure and High Cholesterol Levels | Phase 3 | Completed | 1825 | Pfizer Investigational Site | 2004-05 – 2005-07 |
| [NCT03956368](https://clinicaltrials.gov/study/NCT03956368) | Efficacy of Atorvastatin in Chronic Subdural Haematoma | Phase 3 | Unknown | 690 | Prince of Wales Hospital · Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital，另有 4 間 | 2020-01-09 – 2023-03-16 |
| [NCT03625089](https://clinicaltrials.gov/study/NCT03625089) | Impact of Nurse-led Programme With Carotid Ultrasound on Addressing Cardiovascular Risk in Patients With Arthritis | N/A | Withdrawn | 0 | Department of Medicine and Therapeutics | 2018-09-01 – 2020-09-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-atorvastatin-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分許可證：

<!-- review:begin hk-lic-20261117-atorvastatin-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有至少 20 張有效的單一成分許可證（資料可能不完整），以下列出 5 張：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-atorvastatin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57246 | LIPIGET TAB 20MG | 單一成分 | CHARIOT PHARMA LIMITED | 有效 |
| HK-66318 | ATORVASTATIN TABLETS 20MG | 單一成分 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-60719 | ATOTY FC TAB 10MG | 單一成分 | KAI YUEN PHARMACEUTICAL CO | 有效 |
| HK-67373 | CHLOVAS-20 TABLETS 20MG | 單一成分 | MEDILINE (HONG KONG) COMPANY LIMITED | 有效 |
| HK-42330 | LIPITOR TAB 40MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 94 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-atorvastatin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Atorvastatin 在資料中有 94 項註冊，其中 93 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | atorvastatin (as calcium) | 75 |
| 有效成分組合（註冊名單原文） | amlodipine (as besilate); atorvastatin (as calcium) | 15 |
| 有效成分組合（註冊名單原文） | atorvastatin (as calcium); ezetimibe | 3 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 16 |
| 註冊證持有商 | HIND WING CO LTD | 14 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 8 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 6 |
| 註冊證持有商 | AUROBINDO PHARMA LIMITED | 4 |
| 註冊證持有商 | 其餘 20 項 | 45 |
| 製劑類別 | 單一成分 | 75 |
| 製劑類別 | 複方 | 18 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 93 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-atorvastatin-1 -->

## 安全性考量

- **藥物交互作用**：共查得 100 筆交互作用，主要包括：
  - 重大：Clarithromycin
  - 中度：Aprepitant、Omeprazole、Cimetidine、Clotrimazole、Dexamethasone、Eliglustat、Metronidazole、Miconazole、Rosuvastatin、Simvastatin 等
- **HIV 治療相關**：atorvastatin 經 CYP3A4 代謝，與蛋白酶抑制劑及增效劑併用會升高 atorvastatin 暴露量，需依規範限制劑量。
- 其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有 1 個完成的 Phase 3 隨機試驗（NCT01766076，n=30）與數個 Phase 2 試驗，但規模小，且主要針對免疫活化與血脂，而非病毒本身；較大型的 Phase 3（NCT03037372）狀態未知。
- 與 PI 的 CYP3A4 交互作用需嚴格控管。

**若要推進需要：**
- 取得較大型、完成且有明確 HIV 相關終點（免疫活化、心血管事件）的隨機試驗結果
- 確認 NCT03037372 的實際進展與結果
- 補齊作用機轉資料與原廠仿單的警語及禁忌症
- 建立與 PI 及增效劑併用時的劑量上限與監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有至少 20 張有效的單一成分許可證（資料可能不完整），以下列出 5 張：」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lipitor (atorvastatin calcium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a60cc18b-0631-4cf0-b021-9f52224ece65) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 93 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

