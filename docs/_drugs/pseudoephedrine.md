---
layout: default
title: Pseudoephedrine
parent: 僅模型預測 (L5)
nav_order: 746
drugbank_id: DB00852
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-15
monitor_inn: "Pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
description: "Pseudoephedrine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：91 張（有效 84 張）"
---

# Pseudoephedrine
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

## Pseudoephedrine: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Pseudoephedrine（偽麻黃鹼）是一種擬交感神經減鼻充血劑，原本用於過敏性鼻炎、血管運動性鼻炎、咽炎與感冒等上呼吸道症狀。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，但目前**沒有臨床試驗**，僅有 **7 篇文獻**（多為綜述與動物模型），且鼻腔疾病大致涵蓋其既有適應症，並非真正的新適應症。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 84 張／共 91 張） |
| 許可證數 | 91 張（有效 84 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Pseudoephedrine 作用機轉（非官方翻譯）：「正腎上腺素轉運體釋放劑」。英文原文："Norepinephrine transporter releasing agent"（[ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Pseudoephedrine 是間接擬交感神經藥物，具有 α-腎上腺素受體活性，可使鼻黏膜血管收縮，進而減輕鼻塞。

原適應症（過敏性鼻炎、血管運動性鼻炎、鼻咽炎等）本身就屬於鼻腔疾病範疇。因此「鼻腔疾病」較像是涵蓋既有用途的上位分類，而非真正的藥物再利用目標。模型的高分主要反映與既有適應症的重疊，而非新發現。

已檢索到的文獻支持其減鼻充血作用：一項比較口服與局部減鼻充血效果的研究（d-pseudoephedrine 對比 phenylpropanolamine），以及數個以減鼻充血劑作為藥理對照的犬、貓鼻塞模型。

---

## 臨床試驗證據

目前無相關臨床試驗登記

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Review | Allergy Asthma Proc | 非過敏性鼻炎的分類（發炎性與非發炎性）與症狀概述 |
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | 臨床藥理研究 | Am J Rhinol | 以鼻音反射測量法比較 d-pseudoephedrine 與 phenylpropanolamine 口服及局部的減鼻充血效果 |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | 動物模型（犬） | Am J Rhinol | 以豚草致敏犬建立過敏性鼻塞模型，並以鼻音反射測量法評估 |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | 動物模型（犬） | J Pharmacol Toxicol Methods | 建立非侵入性慢性犬鼻塞模型，用於研究減鼻充血藥物機轉 |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | 動物模型（前臨床） | J Pharmacol Exp Ther | 選擇性 α2c 腎上腺素受體促效劑在鼻塞動物模型中的效果 |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | 動物模型（貓） | Am J Rhinol Allergy | Loratadine 與 montelukast 併用在貓模型中產生減鼻充血效果；亦探討 d-pseudoephedrine 搭配 desloratadine |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | 動物模型（犬，方法學） | Am J Rhinol | 以化合物 48/80 誘發鼻塞，建立犬鼻音反射測量模型 |

---

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出 5 張主要許可證（資料中未提供劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-pseudoephedrine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效單一成分許可證，」。已更正：HK-54429、HK-54211 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 現行名單另有 2026-03 版之後新增的本藥註冊 HK-69033、HK-69034（loratadine 複方）、HK-69088（triprolidine 複方）、HK-69174（單方），已補收（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-pseudoephedrine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50092 | PSEUDOEPHEDRINE HYDROCHLORIDE (ZHEJIANG APELOA) | 單一成分 | SHIN KEE DRUG CO LTD | 有效 |
| HK-62991 | NASAFED TABLETS 60MG | 單一成分 | SINO PACIFIC PHARMA COMPANY LIMITED | 有效 |
| HK-64853 | VASOCEDINE PSEUDOEPHEDRINE TABLETS 60MG | 單一成分 | JACOBSON MEDICAL (HONG KONG) LIMITED | 已註銷 |
| HK-50328 | VICODRINE TAB 60MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-44693 | LOGICIN SINUS TAB 60MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

上表列出其中 5 張（共 91 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-pseudoephedrine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pseudoephedrine 在資料中有 91 項註冊，其中 84 項仍在現行名單，7 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pseudoephedrine hydrochloride; triprolidine hydrochloride | 27 |
| 有效成分組合（註冊名單原文） | pseudoephedrine hydrochloride | 15 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; paracetamol; pseudoephedrine hydrochloride | 5 |
| 有效成分組合（註冊名單原文） | loratadine; pseudoephedrine sulfate | 4 |
| 有效成分組合（註冊名單原文） | codeine phosphate; pseudoephedrine hydrochloride; triprolidine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | carbinoxamine maleate; pseudoephedrine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | 其餘 17 項 | 27 |
| 註冊證持有商 | LSB (HK) LIMITED | 7 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 6 |
| 註冊證持有商 | BAYER HEALTHCARE LIMITED | 6 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 5 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 5 |
| 註冊證持有商 | 其餘 30 項 | 55 |
| 製劑類別 | 複方 | 69 |
| 製劑類別 | 單一成分 | 15 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 84 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pseudoephedrine-1 -->

## 安全性考量

- **禁忌症（知識圖譜推測，非仿單內容）**：模型資料庫中標示與下列疾病有禁忌關聯，包括高血壓、冠狀動脈疾病、充血性心衰竭、中風與腦血管疾病、肝衰竭與肝病、腎臟病、癲癇、甲狀腺功能低下、糖尿病與糖尿病酮酸中毒、良性前列腺增生、消化性潰瘍、發炎性腸道疾病、胰臟炎、膽囊疾病、慢性阻塞性肺病、藥物濫用或依賴、凝血疾病等。實際禁忌請以仿單為準。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分範例。
  - 中度：降血糖藥物，如 Acarbose、Glimepiride、Glipizide、Glyburide、Canagliflozin、Dapagliflozin、Empagliflozin、Exenatide、各類胰島素。
  - 中度：Diethylpropion。
  - 輕度：Ascorbic acid。

其餘警語與禁忌的仿單資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 「鼻腔疾病」主要涵蓋 Pseudoephedrine 既有適應症，不是真正的新用途；高預測分數大多反映這種重疊。
- 無任何臨床試驗，文獻僅為綜述、藥理研究與動物模型，證據停留在 L4。
- 藥物具心血管等多項潛在禁忌，且仿單安全性資料尚未取得。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症文字
- 補充詳細的作用機轉資料（MOA）
- 釐清「鼻腔疾病」中是否存在現有適應症以外的具體亞型（例如鼻竇炎、鼻息肉相關鼻塞）
- 若確定有新亞型，再設計針對該族群的臨床研究，並納入心血管風險評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效單一成分許可證，」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 84 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

