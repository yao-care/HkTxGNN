---
layout: default
title: Potassium Chloride
parent: 中證據等級 (L3-L4)
nav_order: 718
evidence_level: L4
indication_count: 1
last_modified_at: 2026-12-01
monitor_inn: "POTASSIUM CHLORIDE"
predicted_indications: ["renal tubular acidosis"]
description: "Potassium Chloride：預測新適應症為腎小管酸中毒 (renal tubular acidosis)（證據等級 L4）。香港藥劑製品註冊：82 張（有效 80 張）"
---

# Potassium Chloride
{: .fs-9 }

證據等級: **L4** | 預測適應症: **1** 個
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

## Potassium Chloride: 腎小管酸中毒 (renal tubular acidosis)
{: .text-alpha }

## 一句話總結

Potassium Chloride（氯化鉀）是常用的鉀離子補充劑，原本用於治療缺鉀症與便秘。
TxGNN 模型預測它可能對**腎小管酸中毒 (Renal Tubular Acidosis, RTA)** 有效，
目前**沒有臨床試驗**，僅有 **18 篇文獻**（多為病例報告與綜述）支持這個方向，且多數只說明 RTA 併發低血鉀時需要補鉀。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 腎小管酸中毒 (renal tubular acidosis) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 80 張／共 82 張） |
| 許可證數 | 82 張（有效 80 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Potassium Chloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「鉀離子 (K + ) 是大多數身體組織中主要的細胞內陽離子。鉀離子參與多種重要的生理過程，包括維持細胞內張力；傳導神經衝動；心肌、骨骼肌及平滑肌的收縮；以及維持正常的腎功能。」英文原文："The potassium ion (K + ) is the principal intracellular cation of most body tissues. Potassium ions participate in a number of essential physiological processes including the maintenance of intracellular tonicity; the transmission of nerve impulse; the contraction of cardiac, skeletal and smooth muscle; and the maintenance of normal renal function."（[DailyMed: Potassium Chloride Extended-Release (potassium chloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bae6f0f-58ca-490f-a725-8ec4bc6ba514)，版本日期 2026-11-03；查閱日期 2026-12-01）。氯化鉀的基本作用是直接補充體內鉀離子，矯正鉀缺乏。

遠端腎小管酸中毒（dRTA）常造成尿鉀流失與低血鉀，嚴重時可引發低血鉀性週期性麻痺等併發症。因此在 RTA 病人中，氯化鉀可作為**支持性、症狀性**的治療，用來矯正低血鉀。文獻中的多個病例（例如 Sjögren 症候群合併 RTA 的病人）也是以靜脈或口服氯化鉀處理急性低血鉀。

但需要注意：氯化鉀**並不能矯正 RTA 的酸鹼失衡**。RTA 的主要治療是鹼化劑（如檸檬酸鉀或碳酸氫鹽），而氯化鉀中的氯離子還可能加重高氯性酸中毒，因此一般不如檸檬酸鉀合適。TxGNN 的高分很可能反映了「RTA 與低血鉀」的已知關聯，是計算預測，並非氯化鉀可治療 RTA 的臨床證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下列出相關性較高的文獻，多為病例報告、綜述與世代研究，沒有 RCT。第 10 篇為獸醫文獻，與人類 RTA 治療無關，故未列入。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38445406](https://pubmed.ncbi.nlm.nih.gov/38445406/) | 2023 | 世代（基因型-表型） | La Tunisie medicale | 突尼西亞 dRTA 的基因型與表型關聯；dRTA 特徵包括高氯性代謝性酸中毒、低血鉀、腎鈣質沉著 |
| [786013](https://pubmed.ncbi.nlm.nih.gov/786013/) | 1976 | Review | Am J Med Sci | 低血鉀的成因、後果與矯正；尿鉀排泄過多提示不當的鉀流失 |
| [6277192](https://pubmed.ncbi.nlm.nih.gov/6277192/) | 1982 | Review | Am J Med | 遠端腎元功能異常的綜述 |
| [34748193](https://pubmed.ncbi.nlm.nih.gov/34748193/) | 2022 | Case report | J Nephrol | 懷孕期間 dRTA 合併低血鉀性週期性麻痺 |
| [40288831](https://pubmed.ncbi.nlm.nih.gov/40288831/) | 2025 | 病例報告＋文獻回顧 | Nefrologia | 懷孕期間原發性 RTA 與周產期預後 |
| [37727491](https://pubmed.ncbi.nlm.nih.gov/37727491/) | 2023 | Case report | World J Clin Cases | 懷孕期間發現的不完全性 dRTA |
| [34595212](https://pubmed.ncbi.nlm.nih.gov/34595212/) | 2021 | Case report | Case Rep Nephrol Dial | 第一型 RTA 伴嚴重低血鉀（1.6 mEq/L）與腎結石，以氯化鉀輸注治療 |
| [40654398](https://pubmed.ncbi.nlm.nih.gov/40654398/) | 2024 | Case report | JNMA | Sjögren 症候群以低血鉀表現，給予靜脈氯化鉀 |
| [1468597](https://pubmed.ncbi.nlm.nih.gov/1468597/) | 1992 | Case report | Nihon Naibunpi Gakkai zasshi | 橋本氏甲狀腺炎合併 dRTA，長期口服氯化鉀 |
| [28509102](https://pubmed.ncbi.nlm.nih.gov/28509102/) | 2015 | Case report | CEN Case Rep | 兒童 Sjögren 症候群合併 dRTA 與自體免疫甲狀腺低下 |

---

<!-- review:begin hk-lt-20261225-potassium_chloride-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Potassium Chloride 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00284128](https://clinicaltrials.gov/study/NCT00284128) | AVE7688 in Patients With Mild to Moderate Blood Pressure | Phase 2/3 | Completed | 1940 | Sanofi-Aventis Administrative Office | 2005-12 – 2008-03 |
| [NCT03142620](https://clinicaltrials.gov/study/NCT03142620) | Effect of Vitamin D on Drug Resistant Helicobacter Pylori (HP) Eradication Study | Phase 3 | Unknown | 96 | Prince of Wales Hospital | 2015-03 – 2017-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-potassium_chloride-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，劑型包括口服緩釋製劑、注射濃縮液及輸注液。下表列出 5 張主要許可證，許可證資料中未載明核准適應症文字與劑型欄位。

<!-- review:begin hk-lic-20261117-potassium_chloride-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效許可證，皆為單一成分，」。已更正：HK-64801 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-potassium_chloride-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68379 | KALINOR RETARD PROLONGED-RELEASE CAPSULES 600MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-68298 | POTASSIUM CHLORIDE EXTENDED-RELEASE TABLETS USP 600MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |
| HK-66819 | POTASSIUM CHLORIDE EXTENDED-RELEASE TABLETS USP 600MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-68416 | POTASSIUM CHLORIDE CONCENTRATE FOR SOLUTION FOR INFUSION 14.9% W/V | 單一成分 | B. BRAUN MEDICAL (HK) LTD | 有效 |
| HK-54904 | 0.15% POTASSIUM CHLORIDE AND 5% GLUCOSE IV INF | 複方 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |

上表列出其中 5 張（共 82 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-potassium_chloride-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Potassium Chloride 在資料中有 82 項註冊，其中 80 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | potassium chloride | 13 |
| 有效成分組合（註冊名單原文） | calcium chloride dihydrate; potassium chloride; sodium chloride; sodium lactate | 8 |
| 有效成分組合（註冊名單原文） | glucose; potassium chloride | 6 |
| 有效成分組合（註冊名單原文） | potassium chloride; sodium chloride | 6 |
| 有效成分組合（註冊名單原文） | glucose; potassium chloride; sodium chloride | 5 |
| 有效成分組合（註冊名單原文） | glucose; potassium chloride; sodium chloride; sodium citrate | 4 |
| 有效成分組合（註冊名單原文） | 其餘 27 項 | 38 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 17 |
| 註冊證持有商 | B. BRAUN MEDICAL (HK) LTD | 11 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 11 |
| 註冊證持有商 | LUEN CHEONG HONG LTD | 9 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 4 |
| 註冊證持有商 | 其餘 21 項 | 28 |
| 製劑類別 | 複方 | 67 |
| 製劑類別 | 單一成分 | 13 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 80 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-potassium_chloride-1 -->

## 安全性考量

- **知識圖譜標示的相關禁忌疾病**（非仿單文字，僅供參考）：腎臟疾病、無尿症、高血壓、充血性心衰竭、心臟病、冠狀動脈疾病、消化性潰瘍、胰臟炎、肝病、膽囊疾病、癲癇、慢性阻塞性肺病、高鈣血症、腎鈣質沉著、鎌刀型貧血、威爾森氏病等。
- **藥物交互作用**（共 100 筆，以下為部分重點）：
  - 重大（Major）：Amiloride（保鉀利尿劑）、Benazepril（ACE 抑制劑）、Olmesartan、Valsartan、Azilsartan（ARB 類）、Amitriptyline，以及多種抗膽鹼藥物（Atropine、Hyoscyamine、Glycopyrronium、Benzatropine、Biperiden 等）和部分抗組織胺（Chlorpheniramine、Brompheniramine 等）。
  - 中度（Moderate）：Ibuprofen、Ketorolac、Aliskiren。
  - 輕微（Minor）：Cyanocobalamin。
  - 與保鉀利尿劑、ACE 抑制劑、ARB 併用時，需特別注意高血鉀風險。

詳細警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有 L4 等級證據：沒有臨床試驗，文獻以病例報告與綜述為主。
- 氯化鉀只能矯正 RTA 伴隨的低血鉀，無法矯正酸中毒；氯離子還可能加重高氯性酸中毒，臨床上多以檸檬酸鉀或碳酸氫鹽為主。因此較適合視為「支持性治療」，而非新的 RTA 適應症。

**若要推進需要：**
- 取得香港衛生署的仿單警語與禁忌資料，完成安全性篩選。
- 補充作用機轉資料（MOA）。
- 設計比較氯化鉀與檸檬酸鉀／碳酸氫鹽在 RTA 病人的研究，評估血鉀與酸鹼指標。
- 釐清臨床定位：是作為低血鉀的輔助治療，或是否有實際新增適應症的價值。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效許可證，皆為單一成分，」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Potassium Chloride Extended-Release (potassium chloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bae6f0f-58ca-490f-a725-8ec4bc6ba514) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 80 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

