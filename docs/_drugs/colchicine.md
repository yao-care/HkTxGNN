---
layout: default
title: Colchicine
parent: 僅模型預測 (L5)
nav_order: 226
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Colchicine：預測新適應症為惡性瘧原蟲瘧疾 (Plasmodium falciparum malaria)（證據等級 L5）。原適應症：痛風、家族性地中海熱"
monitor_inn: "COLCHICINE"
predicted_indications: ["Plasmodium falciparum malaria", "dermatofibrosarcoma protuberans"]
---

# Colchicine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Colchicine：從痛風到瘧疾（惡性瘧原蟲 Plasmodium falciparum malaria）
{: .text-alpha }

## 一句話總結

Colchicine（秋水仙素）原本用於治療痛風與家族性地中海熱。
TxGNN 模型預測它可能對**惡性瘧原蟲瘧疾 (Plasmodium falciparum malaria)** 有效，但目前**沒有臨床試驗**，僅有 **2 篇間接相關的前臨床文獻**，證據非常薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 痛風、家族性地中海熱 |
| 預測新適應症 | 惡性瘧原蟲瘧疾 (Plasmodium falciparum malaria) |
| TxGNN 預測分數 | 0.9960 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Colchicine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「秋水仙素（Colchicine）治療痛風的有效性，據推測是由於其能阻斷滑液中單鈉尿酸鹽結晶所誘發的嗜中性球介導發炎反應。秋水仙素可干擾β-微管蛋白聚合成微管，從而阻止嗜中性球的活化、去顆粒化及向發炎部位的遷移。」英文原文："Colchicine’s effectiveness as a treatment for gout has been postulated to be due to its ability to block neutrophil-mediated inflammatory responses induced by monosodium urate crystals in synovial fluid. Colchicine disrupts the polymerization of β-tubulin into microtubules, thereby preventing the activation, degranulation, and migration of neutrophils to sites of inflammation."（[DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2)，版本日期 2026-10-16；查閱日期 2026-11-19）。已知 colchicine 是微管破壞劑，會抑制微管蛋白（tubulin）聚合，並影響嗜中性白血球趨化與發炎反應，因此在痛風與家族性地中海熱中有療效。

在瘧疾方面，機轉上的連結只是推測：其他微管干擾物（例如薑黃素）曾被發現會破壞瘧原蟲的微管，顯示微管可能是寄生蟲的弱點。另一篇文獻探討 pfmdr1 基因在哺乳動物細胞中的表現與藥物敏感性，可能與 colchicine 作為 P-醣蛋白受質有關。不過這兩篇都沒有顯示 colchicine 本身對瘧疾有效。

此外，colchicine 治療指數窄，對宿主細胞也有毒性，要用於抗瘧疾相當有疑慮。0.996 的高分是模型的計算預測，不等於臨床證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23505424](https://pubmed.ncbi.nlm.nih.gov/23505424/) | 2013 | 體外／前臨床 | PloS one | 研究對象為薑黃素而非 colchicine；發現薑黃素會破壞惡性瘧原蟲的微管 |
| [7511206](https://pubmed.ncbi.nlm.nih.gov/7511206/) | 1994 | 體外／前臨床 | Molecular and cellular biology | pfmdr1 基因在哺乳動物細胞中表現，與對氯喹的敏感性增加有關 |

---

<!-- review:begin hk-lt-20261225-colchicine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Colchicine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03310125](https://clinicaltrials.gov/study/NCT03310125) | Colchicine For The Prevention Of Perioperative Atrial Fibrillation In Patients Undergoing Thoracic Surgery (COP-AF) | Phase 3 | Completed | 3209 | Prince of Wales Hospital · Tuen Mun Hospital | 2018-02-14 – 2023-06-23 |
| [NCT05503225](https://clinicaltrials.gov/study/NCT05503225) | Colchicine Use in Intracranial Atherosclerotic Disease | Phase 2 | Recruiting | 72 | Chinese University of Hong Kong | 2022-11-28 – 2028-05-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-colchicine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-37807 | COLGOUT TAB 0.5MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-60077 | COLCHICINE TAB 0.5MG | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-44403 | COLCHICINE TAB 500MCG (SYNCO) | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-66396 | PROCHIC TABLETS 0.6MG | 單一成分 | DELTAPHARM LIMITED | 有效 |
| HK-60287 | COLCHILY TAB 0.6MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-colchicine-1 -->

> **查核更正（2026-12-01）**：原文為「（共 10 張有效單方許可證，此處列出 5 張。）」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-colchicine-1 -->

---

<!-- review:begin hk-lf-20261225-colchicine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Colchicine 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | colchicine | 10 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 2 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 1 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 1 |
| 註冊證持有商 | DELTAPHARM LIMITED | 1 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | 其餘 4 項 | 4 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-colchicine-1 -->

## 安全性考量

- **禁忌／需謹慎的疾病（來自知識圖譜，非仿單內容）**：肝衰竭、血液疾病、血小板減少、嗜中性白血球減少與顆粒球缺乏症、再生不良性貧血、消化性潰瘍、肌病變與橫紋肌溶解、腹瀉性疾病、腎功能不全、急性尿酸腎病變等。
- **藥物交互作用**：共查得 100 筆，以下為部分重大（Major）交互作用：
  - Clarithromycin、Cobicistat、Aprepitant、Rolapitant（可能影響 CYP3A4／P-醣蛋白代謝）
  - Rosuvastatin、Simvastatin（可能增加肌肉毒性風險）
  - Eliglustat、Deferiprone
- 中度（Moderate）交互作用包括 Metronidazole、Cimetidine、Chloroquine、Ticagrelor 等。其中 **Chloroquine** 是抗瘧疾藥物，若未來考慮用於瘧疾，需特別留意合併使用。

仿單的警語與禁忌資料尚未取得，詳細資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有模型預測，沒有任何臨床試驗，兩篇文獻也都是間接的前臨床研究（其中一篇研究的甚至不是 colchicine）。
- Colchicine 治療指數窄、對宿主細胞有毒性，且已有許多有效的抗瘧疾藥物，缺乏推進的理由。

**若要推進需要：**
- 體外實驗驗證 colchicine 對惡性瘧原蟲的活性，並評估與宿主細胞毒性之間的選擇性指數
- 作用機轉資料與仿單安全性資料（警語、禁忌）
- 動物模型的療效與安全性數據
- 評估與現有抗瘧疾藥物（如氯喹）合併使用的交互作用

---

### 補充：其他預測適應症

- **隆突性皮膚纖維肉瘤**：分數 0.9937，證據等級 L5，無任何試驗或文獻。該病以手術和 imatinib 治療，colchicine 沒有明顯優勢，建議 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2) |
| 2026-12-01 | 「（共 10 張有效單方，列 5 張）」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

