---
layout: default
title: Mycophenolate Mofetil
parent: 高證據等級 (L1-L2)
nav_order: 603
evidence_level: L2
indication_count: 10
monitor_inn: "MYCOPHENOLATE MOFETIL"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "bone Paget disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "multiple sclerosis", "hemosiderosis", "Heiner syndrome", "African iron overload", "neonatal hemochromatosis"]
last_modified_at: 2026-12-21
description: "Mycophenolate Mofetil：預測新適應症為人類免疫缺乏病毒感染 (HIV infectious disease)（證據等級 L2）。香港藥劑製品註冊：22 張（有效 21 張）"
---

# Mycophenolate Mofetil
{: .fs-9 }

證據等級: **L2** | 預測適應症: **10** 個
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

## Mycophenolate Mofetil: 人類免疫缺乏病毒感染 (HIV infectious disease)
{: .text-alpha }

## 一句話總結

Mycophenolate Mofetil 是一種抑制 IMPDH 的免疫抑制劑，在香港已有多張單一成分許可證。
TxGNN 模型預測它可能對**人類免疫缺乏病毒感染 (HIV infectious disease)** 有效，
目前有 **4 個臨床試驗**和 **20 篇文獻**可供參考，證據等級為 **L2**（含隨機對照試驗，但無 Phase 3 試驗）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 人類免疫缺乏病毒感染 (HIV infectious disease) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 21 張／共 22 張） |
| 許可證數 | 22 張（有效 21 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

Mycophenolate Mofetil 的活性代謝物 mycophenolic acid 會抑制 IMPDH，使淋巴球內的鳥苷核苷酸池下降，進而減少 T 細胞增殖。T 細胞活化程度降低，可能減少 HIV 可複製的目標細胞。根據美國 FDA 核准的 Mycophenolate Mofetil 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Mycophenolate mofetil（MMF）於口服給藥後被吸收，並水解為活性代謝物 mycophenolic acid（MPA）。MPA 是肌苷單磷酸脫氫酶（IMPDH）兩種同功型（第 I 型及第 II 型）的選擇性非競爭性抑制劑，可抑制鳥苷核苷酸合成的從頭合成途徑，並阻斷 DNA 合成。」英文原文："Mycophenolate mofetil (MMF) is absorbed following oral administration and hydrolyzed to mycophenolic acid (MPA), the active metabolite. MPA is a selective uncompetitive inhibitor of the two isoforms (type I and type II) of inosine monophosphate dehydrogenase (IMPDH) leading to inhibition of the de novo pathway of guanosine nucleotide synthesis and blocks DNA synthesis."（[DailyMed: Myhibbin (mycophenolate mofetil) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d9af72d6-7b3e-4c08-94b9-1d8b499cb7f9)，版本日期 2026-07-31；查閱日期 2026-11-19）。

此外，鳥苷三磷酸（GTP）下降可增強鳥苷類似物抗病毒藥物（如 abacavir、didanosine）的活性。小型研究顯示，在抗反轉錄病毒療法中加入本藥，血漿 HIV-1 RNA 有下降趨勢，且未見明顯的免疫功能損害。

不過，免疫抑制在 HIV 感染者身上本身就是安全顧慮，目前也沒有大型確證性試驗。因此這個預測的合理性主要建立在機轉與小型研究上。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00038272](https://clinicaltrials.gov/study/NCT00038272) | Phase 2 | 完成 | 56 | 在 HIV 治療方案中加入 DAPD 或 DAPD 加 MMF 的安全性與療效比較；MMF 並非單獨介入，屬間接證據 |
| [NCT00021489](https://clinicaltrials.gov/study/NCT00021489) | Phase 2 | 撤回 | 0 | 評估 MMF 併用 abacavir 對治療失敗 HIV 患者的安全性與抗病毒活性；未收案，無數據 |
| [NCT01288131](https://clinicaltrials.gov/study/NCT01288131) | Phase 3 | 提前終止 | 8 | 環孢素與 MMF 治療抗 EPO 相關純紅血球再生不良；與 HIV 關聯間接 |
| [NCT00112593](https://clinicaltrials.gov/study/NCT00112593) | 不適用 | 完成 | 5 | HIV 陽性患者異體幹細胞移植，MMF 為移植後免疫抑制的一部分；屬間接證據 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [15353978](https://pubmed.ncbi.nlm.nih.gov/15353978/) | 2004 | RCT | AIDS | 初治 HIV-1 患者在 HAART 加或不加 MMF，比較血漿 HIV-1 RNA 下降速率與潛伏感染細胞庫 |
| [15871638](https://pubmed.ncbi.nlm.nih.gov/15871638/) | 2005 | 臨床藥動/藥效研究 | Clin Pharmacokinet | 低劑量 MMF 併用 abacavir、efavirenz、nelfinavir 的藥動學與藥效學 |
| [16379601](https://pubmed.ncbi.nlm.nih.gov/16379601/) | 2005 | 臨床研究 | AIDS Res Hum Retroviruses | MMF 加 HAART 對初治 HIV-1 患者 T 細胞增殖與免疫重建無明顯不良影響 |
| [12352149](https://pubmed.ncbi.nlm.nih.gov/12352149/) | 2002 | 病例系列 | J Acquir Immune Defic Syndr | 5 名治療失敗患者加用 MMF 後，細胞內 dGTP 下降，血漿 HIV-1 RNA 降低 |
| [17017956](https://pubmed.ncbi.nlm.nih.gov/17017956/) | 2006 | Review | Curr Top Med Chem | 探討以免疫抑制藥物調控 HIV 疾病中的免疫活化 |
| [16515490](https://pubmed.ncbi.nlm.nih.gov/16515490/) | 2006 | Review | Curr Pharm Des | 以 virostatic 策略針對 HIV 感染 |
| [12003181](https://pubmed.ncbi.nlm.nih.gov/12003181/) | 2002 | Review | J Biol Regul Homeost Agents | 免疫調節在 HIV-1 長期控制中的潛在角色 |
| [41118390](https://pubmed.ncbi.nlm.nih.gov/41118390/) | 2025 | 前臨床/體外研究 | J Clin Invest | 以抗增殖藥物選擇性清除受 HIV 感染的 T 細胞株 |
| [20840478](https://pubmed.ncbi.nlm.nih.gov/20840478/) | 2010 | 回溯性研究 | Am J Transplant | 27 名 HIV 感染者腎臟移植，免疫抑制方案含 MMF |
| [19112763](https://pubmed.ncbi.nlm.nih.gov/19112763/) | 2008 | 病例報告 | J Drugs Dermatol | HIV 患者的乾癬與乾癬性關節炎以 MMF 治療，安全且有效 |

<!-- review:begin hk-lt-20261225-mycophenolate_mofetil-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Mycophenolate Mofetil 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01363752](https://clinicaltrials.gov/study/NCT01363752) | A Study Looking at Kidney Function in Kidney Transplant Recipients Who Are Taking Anti-rejection Medication Including Tacrolimus and With or Without S… | Phase 4 | Completed | 853 | 5441 | 2011-03-08 – 2013-09-18 |
| [NCT01714817](https://clinicaltrials.gov/study/NCT01714817) | Efficacy and Safety Study of Abatacept to Treat Lupus Nephritis | Phase 3 | Terminated | 695 | Local Institution | 2013-01-22 – 2018-05-30 |
| [NCT00430677](https://clinicaltrials.gov/study/NCT00430677) | Efficacy and Safety Study of Abatacept to Treat Lupus Nephritis | Phase 2/3 | Terminated | 423 | Local Institution | 2007-06 – 2011-08 |
| [NCT02630628](https://clinicaltrials.gov/study/NCT02630628) | Efficacy and Safety of Tacrolimus Versus Mycophenolate in Lupus Nephritis | Phase 3 | Completed | 130 | The University of Hong Kong | 2015-12-05 – 2024-12-27 |
| [NCT01499355](https://clinicaltrials.gov/study/NCT01499355) | BIIB023 Proof-of-Concept Study in Participants With Lupus Nephritis | Phase 2 | Terminated | 276 | Research Site | 2012-07 – 2015-12 |
| [NCT01930890](https://clinicaltrials.gov/study/NCT01930890) | BIIB023 Long-Term Extension Study in Subjects With Lupus Nephritis | Phase 2 | Terminated | 87 | Research Site | 2013-11 – 2016-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 6 項，表中列出 6 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-mycophenolate_mofetil-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-44333 | CELLCEPT TAB 500MG | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-41757 | CELLCEPT CAP 250MG | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-62451 | CELLCEPT POWDER FOR ORAL SUSPENSION 1G/5ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-59026 | MICOCEPT TAB 500MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-65892 | ACCORD MYCOPHENOLATE MOFETIL POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 50… | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261117-mycophenolate_mofetil-1 -->

> **查核更正（2026-11-24）**：原文為「本次整理至少有 20 張有效的單一成分許可證，清單可能不完整。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-mycophenolate_mofetil-1 -->

<!-- review:begin hk-lf-20261225-mycophenolate_mofetil-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mycophenolate Mofetil 在資料中有 22 項註冊，其中 21 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mycophenolate mofetil | 21 |
| 註冊證持有商 | ROCHE HONG KONG LIMITED | 4 |
| 註冊證持有商 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 3 |
| 註冊證持有商 | HIND WING CO LTD | 2 |
| 註冊證持有商 | HOVID LIMITED | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | 其餘 5 項 | 8 |
| 製劑類別 | 單一成分 | 21 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 21 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mycophenolate_mofetil-1 -->

## 安全性考量

- **藥物交互作用**：共查得 92 筆交互作用。其中屬**嚴重**等級的有活性碳；中度的有質子幫浦抑制劑（rabeprazole、omeprazole、esomeprazole、lansoprazole、dexlansoprazole）、抗生素（doxycycline、amoxicillin、tetracycline、clarithromycin、minocycline、vancomycin、kanamycin、paromomycin），以及含鎂、鋁、鈣的制酸劑；輕微的有鋅鹽與鐵劑。
- **需特別留意的情況**：本藥作用於淋巴球與造血系統，對骨髓抑制、嚴重感染（如巨細胞病毒、單純疱疹、帶狀疱疹、進行性多灶性白質腦病）、惡性腫瘤（如淋巴瘤、皮膚癌）及再生不良性貧血等病況需格外審慎。此為模型資料庫的關聯，並非仿單文字。
- 主要警語與禁忌的詳細內容請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 機轉上有合理依據，且有 1 項隨機對照試驗（PMID 15353978）與 1 項隨機雙盲 Phase 2 試驗（NCT00038272）支持，證據等級為 L2。但這些研究規模小、年代較早，且無 Phase 3 試驗，同時 MMF 的免疫抑制特性對 HIV 患者有風險，不宜直接採用。

**若要推進需要：**
- 取得 RCT（PMID 15353978）的完整結果，確認對病毒量與潛伏庫的實際效果
- 設計以 MMF 為單一明確介入的較大規模對照試驗
- 制定免疫抑制與機會性感染的監測計畫，包括 CD4 計數、病毒量與血液學指標
- 取得香港原廠仿單，確認警語、禁忌與交互作用處置
- 針對與抗反轉錄病毒藥物的交互作用，建立用藥指引

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本次整理至少有 20 張有效的單一成分許可證，清單可能不完整。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Myhibbin (mycophenolate mofetil) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d9af72d6-7b3e-4c08-94b9-1d8b499cb7f9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 21 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 6 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

