---
layout: default
title: Omeprazole
parent: 僅模型預測 (L5)
nav_order: 645
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "OMEPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Omeprazole：預測新適應症為Duodenal obstruction（證據等級 L5）。香港藥劑製品註冊：43 張（有效 42 張）"
---

# Omeprazole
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

## Omeprazole: Duodenal obstruction
{: .text-alpha }

## 一句話總結

Omeprazole 是質子幫浦抑制劑，原本用於胃潰瘍、十二指腸潰瘍、胃食道逆流症與 Zollinger-Ellison 症候群等酸相關疾病。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Duodenal obstruction |
| TxGNN 預測分數 | 0.9964 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 42 張／共 43 張） |
| 許可證數 | 43 張（有效 42 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Omeprazole 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Omeprazole屬於一類抗分泌化合物，即經取代的苯并咪唑類，其透過專一性抑制胃壁細胞分泌表面的H + /K + ATPase酵素系統來抑制胃酸分泌。由於此酵素系統被視為胃黏膜內的酸（質子）幫浦，omeprazole被定性為胃酸幫浦抑制劑，因其可阻斷胃酸生成的最終步驟。」英文原文："Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production."（[DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179)，版本日期 2024-03-19；查閱日期 2026-11-19）。根據已知資訊，Omeprazole 是質子幫浦抑制劑，能抑制胃酸分泌，並已用於胃食道逆流症、食道炎與消化性潰瘍。這些疾病與十二指腸胃逆流（膽汁與十二指腸內容物逆流入胃）在病理上有部分重疊，因此模型給出高分。

酸抑制可能減輕酸與膽汁混合逆流造成的黏膜傷害與症狀，但 **Omeprazole 並不會減少膽汁逆流本身**。

需要特別注意的是，大鼠研究（PMID 10389684、8943968、33027361）顯示，在十二指腸胃逆流的情況下合併胃酸阻斷，可能促進前腸黏膜增生與胃部致癌，這是需要釐清的安全性訊號。人體資料目前僅限於 Barrett 食道的小型機轉研究（PMID 10994616、9824338）與一項兒童食道膽汁逆流的前瞻性研究（PMID 16641575）。0.9964 的預測分數與既有逆流適應症的重疊相符，但終究只是模型預測。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02685150](https://clinicaltrials.gov/study/NCT02685150) | 不適用 | 完成 | 157 | 以內視鏡三模影像區分功能性消化不良與逆流疾病，屬診斷研究，並未測試 Omeprazole，僅有背景參考價值 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18679668](https://pubmed.ncbi.nlm.nih.gov/18679668/) | 2008 | Review | Eur J Clin Pharmacol | PPI 臨床使用與藥動學更新，為消化性潰瘍、胃食道逆流症等的首選藥物 |
| [10994616](https://pubmed.ncbi.nlm.nih.gov/10994616/) | 2000 | 人體機轉研究 | Scand J Gastroenterol | 探討 Omeprazole 對 Barrett 食道患者胃竇十二指腸胃逆流的影響 |
| [9824338](https://pubmed.ncbi.nlm.nih.gov/9824338/) | 1998 | 人體機轉研究 | Gut | 每日兩次 20 mg Omeprazole 對 Barrett 食道的十二指腸胃逆流與胃食道膽汁逆流的影響 |
| [16641575](https://pubmed.ncbi.nlm.nih.gov/16641575/) | 2006 | 前瞻性研究（兒童） | J Pediatr Gastroenterol Nutr | 以 PPI 治療兒童食道膽汁逆流的前瞻性研究 |
| [12836018](https://pubmed.ncbi.nlm.nih.gov/12836018/) | 2003 | 描述性臨床研究 | Eur J Pediatr | 6 名兒童與青少年原發性十二指腸胃逆流，對傳統制酸治療反應不佳 |
| [8076761](https://pubmed.ncbi.nlm.nih.gov/8076761/) | 1994 | 生理學研究 | Gastroenterology | 探討 pH、十二指腸胃食道逆流與 Barrett 食道的關係 |
| [10389684](https://pubmed.ncbi.nlm.nih.gov/10389684/) | 1999 | 動物研究（大鼠） | Dig Dis Sci | 胃酸阻斷會促進十二指腸胃逆流誘發的胃部致癌 |
| [8943968](https://pubmed.ncbi.nlm.nih.gov/8943968/) | 1996 | 動物研究（大鼠） | Dig Dis Sci | 十二指腸胃逆流造成前腸黏膜增生，胃酸阻斷會加劇此效應 |
| [33027361](https://pubmed.ncbi.nlm.nih.gov/33027361/) | 2020 | 動物研究（大鼠） | Acta Cir Bras | 探討 Omeprazole 對十二指腸胃逆流大鼠胃腺癌是否具保護作用 |
| [20697939](https://pubmed.ncbi.nlm.nih.gov/20697939/) | 2010 | 臨床研究（針灸，間接） | Chin J Integr Med | 針灸治療胃食道逆流的療效與安全性，與 Omeprazole 無直接關係 |

---

<!-- review:begin hk-lt-20261225-omeprazole-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Omeprazole 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT00003617](https://clinicaltrials.gov/study/NCT00003617) | Chlorambucil Compared With No Further Therapy Following Anti-Helicobacter Therapy in Treating Patients With Low-Grade Lymphoma of the Stomach | Phase 3 | Unknown | 200 | Queen Mary Hospital | 1995-03 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-omeprazole-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67684 | OMEPRAZOLE JEAN-MARIE GASTRO-RESISTANT CAPSULES 20MG | 單一成分 | EUROPHARM LAB CO LTD | 有效 |
| HK-53339 | OMEDIN 20 CAP 20MG (ENTERIC COATED PELLETS) | 單一成分 | DELTAPHARM LIMITED | 有效 |
| HK-49774 | GOMEC CAP 20MG (E.C. GRANULES) | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-44354 | LOSEC MUPS TAB 20MG | 單一成分 | ZUELLIG PHARMA LIMITED | 有效 |
| HK-44353 | LOSEC MUPS TAB 10MG | 單一成分 | ZUELLIG PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 43 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以上僅列出部分許可證。

<!-- review:begin hk-lic-20261117-omeprazole-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單方許可證，目前沒有已註銷者；以上僅列出 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-omeprazole-1 -->

---

<!-- review:begin hk-lf-20261225-omeprazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Omeprazole 在資料中有 43 項註冊，其中 42 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | omeprazole | 39 |
| 有效成分組合（註冊名單原文） | omeprazole (as magnesium) | 2 |
| 有效成分組合（註冊名單原文） | omeprazole (as sodium) | 1 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 3 |
| 註冊證持有商 | HIND WING CO LTD | 3 |
| 註冊證持有商 | TRENTON-BOMA LTD | 2 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 2 |
| 註冊證持有商 | KAI YUEN PHARMACEUTICAL CO | 2 |
| 註冊證持有商 | 其餘 26 項 | 30 |
| 製劑類別 | 單一成分 | 42 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 42 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-omeprazole-1 -->

## 安全性考量

- **知識圖譜中的禁忌關聯疾病**（非仿單內容）：肝衰竭、肝臟疾病、膽囊疾病、充血性心臟衰竭、骨質疏鬆、停經後骨質疏鬆、骨折、慢性萎縮性胃炎。
- **藥物交互作用**：資料庫共記錄 100 筆，以下為其中較重要者：
  - 重度：Acalabrutinib、Atazanavir
  - 中度：Alprazolam、Amphotericin B、Amikacin、Amphetamine、Apalutamide、Armodafinil、Atorvastatin、Fenofibrate、Hydrochlorothiazide 等
  - 輕度：Lidocaine、Nifedipine、Ambrisentan、Acetylsalicylic acid
- **動物研究訊號**：大鼠模型中，十二指腸胃逆流合併胃酸阻斷可能促進黏膜增生與胃部致癌，尚未在人體證實。

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 唯一的臨床試驗是診斷影像研究，並未測試 Omeprazole；文獻多為動物或小型機轉研究，且沒有任何針對十二指腸胃逆流的對照試驗。
- Omeprazole 不降低膽汁逆流，且動物資料提示酸阻斷可能增加致癌風險，在釐清前不宜推進。

**若要推進需要：**
- 取得香港仿單的警語與禁忌資料，完成安全性篩選
- 取得詳細的作用機轉資料
- 針對十二指腸胃逆流族群設計隨機對照試驗，並以膽汁逆流指標與症狀為終點
- 釐清酸抑制合併膽汁逆流的長期致癌與黏膜增生風險，必要時納入內視鏡追蹤

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單方許可證，目前沒有已註銷者；以上僅列出 5 張。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 42 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

