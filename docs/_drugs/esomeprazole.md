---
layout: default
title: Esomeprazole
parent: 僅模型預測 (L5)
nav_order: 340
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-15
monitor_inn: "ESOMEPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Esomeprazole：預測新適應症為Duodenal obstruction（證據等級 L5）。香港藥劑製品註冊：59 張（有效 58 張）"
---

# Esomeprazole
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

## Esomeprazole: Duodenal obstruction
{: .text-alpha }

## 一句話總結

Esomeprazole 是質子幫浦抑制劑，原本用於消化性潰瘍、胃食道逆流症與 Zollinger-Ellison 症候群等胃酸相關疾病。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Duodenal obstruction |
| TxGNN 預測分數 | 0.9945 |
| 證據等級 | L5（僅有模型預測；唯一文獻為泛論性回顧，未直接討論此適應症） |
| 香港上市 | 上市中（有效許可證 58 張／共 59 張） |
| 許可證數 | 59 張（有效 58 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Esomeprazole 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Esomeprazole屬於一類抗分泌化合物，即取代苯并咪唑類，透過專一性抑制胃壁細胞分泌表面的H+/K+ ATPase酵素系統來抑制胃酸分泌。Esomeprazole在壁細胞的酸性區室中被質子化並轉化，形成活性抑制劑，即非掌性的次磺醯胺。」英文原文："Esomeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H+/K+ ATPase enzyme system at the secretory surface of the gastric parietal cell. Esomeprazole is protonated and converted in the acidic compartment of the parietal cell forming the active inhibitor, the achiral sulphenamide."（[DailyMed: Nexium (esomeprazole magnesium) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4853677-1622-4037-688b-fdf533a11d96)，版本日期 2025-12-19；查閱日期 2026-11-19）。已知 Esomeprazole 是質子幫浦抑制劑，透過抑制胃壁細胞的 H+/K+ ATPase 來抑制胃酸分泌，在胃酸相關疾病中的療效已被證實。

十二指腸胃逆流（膽汁逆流）的主因是十二指腸內容物（膽汁、胰液）逆流回胃，而不是胃酸過多。抑制胃酸或許能減輕胃與食道的黏膜傷害和症狀，但無法處理逆流本身，因此機轉上的關聯是**間接的**。

0.995 的高分只是計算預測，沒有試驗數據支持，不應單獨作為決策依據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18679668](https://pubmed.ncbi.nlm.nih.gov/18679668/) | 2008 | Review | Eur J Clin Pharmacol | 質子幫浦抑制劑是消化性潰瘍、幽門螺旋桿菌感染、胃食道逆流症、NSAID 相關腸胃道損傷及 Zollinger-Ellison 症候群的首選藥物；未直接討論十二指腸胃逆流 |

---

<!-- review:begin hk-lt-20261225-esomeprazole-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Esomeprazole 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00951431](https://clinicaltrials.gov/study/NCT00951431) | Gastric Functions & Proton Pump Inhibitor( PPI) Study | Phase 4 | Completed | 155 | Prince of Wales Hospital | 2009-12-03 – 2016-02-19 |
| [NCT01349413](https://clinicaltrials.gov/study/NCT01349413) | BRAVO Study for Functional Dyspepsia | Phase 4 | Completed | 130 | Prince of Wales Hospital | 2011-08-24 – 2018-07-19 |
| [NCT00251979](https://clinicaltrials.gov/study/NCT00251979) | A Study to Prevent Rebleeding After Initial Successful Primary Endoscopic Haemostasis of a Bleeding Peptic Ulcer | Phase 3 | Completed | 1312 | Research Site | 2005-10 – 2007-12 |
| [NCT00251966](https://clinicaltrials.gov/study/NCT00251966) | ASTERIX: Low Dose ASA and Nexium | Phase 3 | Completed | 960 | Research Site | 2004-05 – 2005-09 |
| [NCT00401752](https://clinicaltrials.gov/study/NCT00401752) | Efficacy and Safety Study of Esomeprazole 20mg qd vs Ranitidine 150mg Bid in Patients With an NSAID-induced Gastric Ulcer | Phase 3 | Completed | 397 | Research Site | 2006-03 – 2008-11 |
| [NCT03142620](https://clinicaltrials.gov/study/NCT03142620) | Effect of Vitamin D on Drug Resistant Helicobacter Pylori (HP) Eradication Study | Phase 3 | Unknown | 96 | Prince of Wales Hospital | 2015-03 – 2017-12 |
| [NCT02840929](https://clinicaltrials.gov/study/NCT02840929) | Effect of Second-look Endoscopy on Peptic Ulcer Rebleeding in Patients With Early Resumption of Antiplatelet Agents | N/A | Terminated | 2 | Queen Mary Hospital | 2016-07 – 2017-09 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 7 項，表中列出 7 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-esomeprazole-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證。許可證資料未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-esomeprazole-1 -->

> **查核更正（2026-11-24）**：原文為「共 20 張有效許可證，以下列出 5 張主要許可證。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-esomeprazole-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-48058 | NEXIUM TAB 20MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-52131 | NEXIUM PDR FOR SOLN FOR INJ/INF 40MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-61717 | ESOMEPRAZOLE SANDOZ GASTRO-RESISTANT TABLETS 20MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-64737 | EMANERA GASTRO-RESISTANT CAPSULES 40MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-67261 | MAXEUM GASTRO-RESISTANT TABLETS 40MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |

上表列出其中 5 張（共 59 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-esomeprazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Esomeprazole 在資料中有 59 項註冊，其中 58 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | esomeprazole (as magnesium) | 52 |
| 有效成分組合（註冊名單原文） | esomeprazole (as sodium) | 6 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 16 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 7 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 4 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 4 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | 其餘 13 項 | 24 |
| 製劑類別 | 單一成分 | 58 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 58 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-esomeprazole-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜，非仿單內容）：肝衰竭、骨質疏鬆、停經後骨質疏鬆、骨折、慢性萎縮性胃炎。
- **藥物交互作用**：資料庫共記錄 100 筆交互作用，已取得的清單中，嚴重（Major）等級包括：
  - Acalabrutinib
  - Atazanavir

  中度（Moderate）等級包括：
  - Atorvastatin
  - Hydrochlorothiazide
  - Fenofibrate
  - Bendamustine
  - Bosutinib
  - Apalutamide
  - Amphotericin B
  - Amikacin

其他警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 十二指腸胃逆流並非由胃酸驅動，Esomeprazole 的機轉只能間接緩解症狀，且沒有任何臨床試驗或直接文獻支持。
- 高預測分數僅為模型輸出，現階段不足以推進。

**若要推進需要：**
- 取得 Esomeprazole 的詳細作用機轉資料，並釐清其對膽汁逆流相關黏膜傷害的實際作用。
- 收集直接針對十二指腸胃逆流的臨床研究（例如質子幫浦抑制劑對膽汁逆流症狀或黏膜病變的研究）。
- 下載並解析香港衛生署的仿單，補齊警語與禁忌。

**補充觀察：** 同一份預測中排名第 3 的**十二指腸潰瘍**，有多項已完成的 Phase 3 試驗（例如 NCT00633932、NCT00633672、NCT00542789）和隨機對照文獻支持。它與原適應症「消化性潰瘍」高度重疊，屬於仿單內或接近仿單內的用途，不算真正的藥物再利用。若要選擇優先評估的方向，此項遠比十二指腸胃逆流合適，建議以 Proceed with Guardrails 另案評估：
- 確認各地區核准的適應症與劑量方案。
- 核對幽門螺旋桿菌的抗藥性資料。
- 留意多重藥物交互作用。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 20 張有效許可證，以下列出 5 張主要許可證。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nexium (esomeprazole magnesium) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4853677-1622-4037-688b-fdf533a11d96) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 58 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 7 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

