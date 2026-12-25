---
layout: default
title: Rosuvastatin
parent: 僅模型預測 (L5)
nav_order: 788
evidence_level: L5
indication_count: 6
monitor_inn: "ROSUVASTATIN"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
last_modified_at: 2026-11-24
description: "Rosuvastatin：預測新適應症為膽固醇酯轉運蛋白缺乏症（證據等級 L5）。原適應症：本資料未收錄香港許可證的核准適應症文字"
---

# Rosuvastatin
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

## Rosuvastatin：從高三酸甘油酯血症與動脈粥狀硬化到膽固醇酯轉運蛋白缺乏症
{: .text-alpha }

## 一句話總結

Rosuvastatin 是一種降血脂藥物，知識圖譜中記錄的相關疾病包含高三酸甘油酯血症、動脈粥狀硬化、腦梗塞與家族性高膽固醇血症等。
TxGNN 模型預測排名第一的新適應症為**膽固醇酯轉運蛋白缺乏症 (cholesterol-ester transfer protein deficiency)**，但目前完全沒有臨床試驗或文獻支持。
證據最完整的候選是排名第三的**HIV 感染 (HIV infectious disease)**，有 **13 個臨床試驗**和 **20 篇文獻**，但多數屬於心血管風險與血脂管理，而非治療感染本身。以下以排名第一的預測為主軸，並補充其他候選。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本資料未收錄香港許可證的核准適應症文字；知識圖譜記錄的相關疾病包含高三酸甘油酯血症、動脈粥狀硬化、腦梗塞、家族性高膽固醇血症等（僅為知識圖譜關係，非核准適應症） |
| 預測新適應症 | 膽固醇酯轉運蛋白缺乏症 |
| TxGNN 預測分數 | 0.9954 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 74 張／共 74 張） |
| 許可證數 | 74 張（有效 74 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rosuvastatin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「CRESTOR 為 HMG‑CoA 還原酶抑制劑；HMG‑CoA 還原酶為將 3‑羥基‑3‑甲基戊二醯輔酶 A 轉化為甲羥戊酸（膽固醇的前驅物）的速率限制酵素。」英文原文："CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol."（[DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee)，版本日期 2026-09-23；查閱日期 2026-11-19）。Rosuvastatin 屬於他汀類（HMG-CoA 還原酶抑制劑），主要作用為降低 LDL-C，並對血脂代謝有調節效果。

膽固醇酯轉運蛋白（CETP）缺乏會使 HDL-C 上升並改變脂蛋白代謝，在生物學上與 rosuvastatin 的脂質調節作用有所重疊。但這僅是計算模型的預測。此外，該病為罕見遺傳特質，常不具臨床危害，是否真有治療需求並不明確。

## 臨床試驗證據

目前無相關臨床試驗登記（針對膽固醇酯轉運蛋白缺乏症）。

## 文獻證據

目前無相關文獻（針對膽固醇酯轉運蛋白缺乏症）。

## 其他預測候選概覽

| 排名 | 預測疾病 | TxGNN 分數 | 證據等級 | 建議 |
|------|---------|-----------|---------|------|
| 2 | 腦幹梗塞 | 0.9944 | L5 | Hold |
| 3 | HIV 感染 | 0.9937 | L2 | Research Question |
| 4 | 低 α 脂蛋白血症 | 0.9925 | L5 | Research Question |
| 5 | 伴有共濟失調步態、無語言及皮質白質減少的神經發展障礙 | 0.9922 | L5 | Hold |
| 6 | ABri 類澱粉變性 | 0.9918 | L5 | Hold |

說明：

- **腦幹梗塞**：僅有兩篇間接文獻（大鼠外泌體合併 rosuvastatin 的前臨床研究、血液透析患者的生物標記研究），沒有任何研究直接針對腦幹梗塞，因此依規則為 L5。該病屬於既有腦中風類別的延伸，並非真正的再利用。
- **低 α 脂蛋白血症**：兩個試驗（攝護腺癌、無關的第一期新藥）與該病不符，文獻為綜述與個案報告，沒有直接研究，因此為 L5。
- **其他兩項**：沒有試驗或文獻，也缺乏明確機轉，需先做標靶或路徑層級的驗證。

## HIV 感染候選的證據摘要

此候選的研究針對 HIV 族群的心血管風險、發炎與血脂管理，與感染治療本身不同。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01218802](https://clinicaltrials.gov/study/NCT01218802) | Phase 2 | 完成 | 147 | 安慰劑對照，評估 96 週 rosuvastatin 對 HIV 患者心血管風險與骨流失的影響 |
| [NCT03037372](https://clinicaltrials.gov/study/NCT03037372) | Phase 3 | 狀態未知 | 320 | 比較 atorvastatin 與 rosuvastatin 對免疫活化與發炎的等效性（他汀間比較） |
| [NCT06317051](https://clinicaltrials.gov/study/NCT06317051) | Phase 3 | 進行中（不招募） | 300 | 因子設計，比較 dapagliflozin 及 rosuvastatin/ezetimibe 與 pitavastatin |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | 完成 | 86 | 比較 rosuvastatin 與 pravastatin 用於接受抗病毒治療的血脂異常患者 |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | 完成 | 10 | 急性冠心症後高劑量 rosuvastatin 與 pravastatin 比較（樣本極小） |
| [NCT02234492](https://clinicaltrials.gov/study/NCT02234492) | Phase 4 | 完成 | 35 | 以冠狀動脈血流儲備與發炎指標為替代終點 |
| [NCT00673582](https://clinicaltrials.gov/study/NCT00673582) | Phase 4 | 提前終止 | 250 | 以頸動脈超音波評估粥狀硬化進展 |
| [NCT01813357](https://clinicaltrials.gov/study/NCT01813357) | Phase 4 | 完成 | 84 | 中度心血管風險 HIV 患者的粥狀硬化進展 |
| [NCT00885495](https://clinicaltrials.gov/study/NCT00885495) | Phase 1/2 | 完成 | 17 | darunavir/ritonavir 的藥動學交互作用研究 |
| [NCT00184951](https://clinicaltrials.gov/study/NCT00184951) | Phase 2 | 完成 | 30 | 與 lopinavir/ritonavir 併用的藥動/藥效研究 |

另有數個 Phase 1 藥動交互作用研究，僅提供劑量與安全參考。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39088828](https://pubmed.ncbi.nlm.nih.gov/39088828/) | 2024 | RCT／次要分析 | AIDS | 男性 HIV 患者中 rosuvastatin 未改善動脈硬度，可能伴隨心臟代謝不良事件 |
| [25514794](https://pubmed.ncbi.nlm.nih.gov/25514794/) | 2015 | 臨床研究 | J Acquir Immune Defic Syndr | 降低血管發炎與 T 細胞、單核球活化 |
| [32955957](https://pubmed.ncbi.nlm.nih.gov/32955957/) | 2021 | 臨床研究 | Infect Dis (Lond) | 降低發炎標記並減緩代謝症候群患者的粥狀硬化進展 |
| [40158388](https://pubmed.ncbi.nlm.nih.gov/40158388/) | 2025 | 機轉／轉譯研究 | EBioMedicine | 探討對 HIV 患者 CD8+ T 細胞記憶潛能與功能的影響 |
| [29804227](https://pubmed.ncbi.nlm.nih.gov/29804227/) | 2018 | 綜述 | Curr Infect Dis Rep | 彙整他汀在 HIV 族群降低心血管風險的角色 |
| [26658651](https://pubmed.ncbi.nlm.nih.gov/26658651/) | 2016 | 綜述 | Curr Opin Infect Dis | 評估他汀改善 HIV 患者心血管結果的證據 |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | 系統性回顧 | Am J Cardiol | 他汀在 HIV 感染者的效用 |
| [27941393](https://pubmed.ncbi.nlm.nih.gov/27941393/) | 2017 | 臨床研究 | AIDS | 先導研究，評估對 HIV 相關 COPD 肺功能的影響 |

<!-- review:begin hk-lt-20261225-rosuvastatin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Rosuvastatin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00371501](https://clinicaltrials.gov/study/NCT00371501) | Aspirin and Statins for Prevention of Atherosclerosis and Arterial Thromboembolism in Systemic Lupus Erythematosus | Phase 4 | Completed | 72 | Tuen Mun Hospital | 2006-06 – 2009-12 |
| [NCT05072405](https://clinicaltrials.gov/study/NCT05072405) | The Interaction of Herbs and Statins | Phase 4 | Completed | 38 | Chinese University of Hong Kong | 2013-01-11 – 2021-08-28 |
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT00241488](https://clinicaltrials.gov/study/NCT00241488) | DISCOVERY Asia - Crestor in Type IIa and IIb Hypercholesteremia | Phase 3 | Completed | 1362 | New Territories | 2003-06 – 2007-02 |
| [NCT06834932](https://clinicaltrials.gov/study/NCT06834932) | A Study to Evaluate the Efficacy, Safety, and Pharmacokinetics of AZD0780 in Participants With Dyslipidaemia | Phase 2/3 | Active Not Recruiting | 432 | Research Site | 2024-12-06 – 2027-02-22 |
| [NCT07930507](https://clinicaltrials.gov/study/NCT07930507) | A Phase III Study to Assess the Effect of FDC Laroprovstat/Rosuvastatin Compared With Laroprovstat, Rosuvastatin, and Placebo on LDL-C in LLT-naïve Pa… | Phase 3 | Not Yet Recruiting | 204 | Research Site | 2026-12-21 – 2027-10-11 |
| [NCT04176978](https://clinicaltrials.gov/study/NCT04176978) | PsA T2T Statin Trial on Carotid and Coronary Atherosclerosis | N/A | Withdrawn | 0 | Department of Medicine and Therapeutics | 2021-04-01 – 2022-12-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 7 項，表中列出 7 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-rosuvastatin-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分許可證。本資料未收錄各許可證的劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-rosuvastatin-1 -->

> **查核更正（2026-11-24）**：原文為「資料顯示至少有 20 張單一成分的有效許可證（清單可能不完整），以下列出 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-rosuvastatin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65620 | ROSETOR 5 TABLETS 5MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-65073 | VICKROSTOR TABLETS 10MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-64427 | ROSUVASTATIN ALVOGEN TABLETS 20MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-61457 | APO-ROSUVASTATIN TABLET 20MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-61936 | PMS-ROSUVASTATIN TABLETS 10MG | 單一成分 | TRENTON-BOMA LTD | 有效 |

上表列出其中 5 張（共 74 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-rosuvastatin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Rosuvastatin 在資料中有 74 項註冊，其中 74 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | rosuvastatin (as calcium) | 74 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 5 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 5 |
| 註冊證持有商 | TRENTON-BOMA LTD | 4 |
| 註冊證持有商 | MEDOCHEMIE (HONG KONG) LIMITED | 4 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 4 |
| 註冊證持有商 | 其餘 23 項 | 52 |
| 製劑類別 | 單一成分 | 74 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 74 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-rosuvastatin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：肝病、膽囊疾病、甲狀腺功能低下、肌病變、橫紋肌溶解症、蛋白尿等。
- **藥物交互作用**（共 100 筆，列出部分）：
  - 重大：Fenofibrate、Atazanavir
  - 中度：Atorvastatin、Ezetimibe、Amiodarone、Bempedoic acid、Paclitaxel、Adalimumab 等
  - 輕微：Levonorgestrel、Norethisterone、Desogestrel

仿單的警語與禁忌資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold（膽固醇酯轉運蛋白缺乏症）**

**理由：**
- 排名第一的預測沒有任何臨床試驗或文獻，證據僅為 L5，且該病多為無症狀的遺傳特質，治療需求不明。
- 值得追蹤的是 HIV 候選：有 Phase 2 安慰劑對照試驗，建議列為研究問題，但證據集中於替代終點與心血管風險管理，且近期文獻結果並不一致。

**若要推進需要：**
- 取得原廠仿單的核准適應症、警語與禁忌，並補齊作用機轉資料
- 針對 CETP 缺乏症，需先釐清臨床需求與生物學驗證
- 針對 HIV 候選，需確認 NCT03037372 與 NCT06317051 的結果，並以硬性心血管終點取得確證性資料
- 評估與抗病毒藥物併用時的交互作用監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「資料顯示至少有 20 張單一成分的有效許可證（清單可能不完整），以下列出 5 張」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 74 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 7 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

