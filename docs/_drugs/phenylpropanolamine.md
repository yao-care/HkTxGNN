---
layout: default
title: Phenylpropanolamine
parent: 僅模型預測 (L5)
nav_order: 694
drugbank_id: DB00397
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "PHENYLPROPANOLAMINE"
predicted_indications: ["nasal cavity disease", "rosacea conjunctivitis", "faucial diphtheria", "cervical disc degenerative disorder"]
description: "Phenylpropanolamine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：34 張（有效 34 張）"
---

# Phenylpropanolamine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Phenylpropanolamine: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Phenylpropanolamine 是一種擬交感神經類的鼻充血緩解劑，原本用於過敏性鼻炎、血管運動性鼻炎、咽炎及感冒等上呼吸道症狀。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，
目前**沒有臨床試驗**，僅有 **3 篇文獻**（1 篇人體比較研究、2 篇動物實驗）。這個預測在很大程度上只是原適應症的延伸，而非真正的新用途。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 34 張／共 34 張） |
| 許可證數 | 34 張（有效 34 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Phenylpropanolamine 作用機轉（非官方翻譯）：「α1a 腎上腺素受體促效劑；正腎上腺素轉運體釋放劑」。英文原文："Alpha-1a adrenergic receptor agonist; Norepinephrine transporter releasing agent"（[ChEMBL CHEMBL1201535 (phenylpropanolamine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201535)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Phenylpropanolamine 是一種兼具間接與直接作用的擬交感神經藥物，可刺激鼻黏膜血管上的 α 腎上腺素受體，造成血管收縮，減少黏膜腫脹並降低鼻阻力。

這個機轉與鼻塞的緩解一致，也與其已知適應症（過敏性鼻炎、血管運動性鼻炎、感冒）高度重疊。因此「鼻腔疾病」其實是原適應症的較廣泛說法，不算真正的老藥新用。

需要特別注意：此藥在美國等多個市場已因出血性中風風險而被撤回或限制使用，這是推進新適應症的重大安全障礙。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | 比較性臨床研究 | American Journal of Rhinology | 以聲學鼻量測法比較 Phenylpropanolamine 與 d-pseudoephedrine 口服及局部的鼻腔減充血效果 |
| [10582118](https://pubmed.ncbi.nlm.nih.gov/10582118/) | 1999 | 前臨床動物實驗 | American Journal of Rhinology | 在貓的鼻充血模型中，組織胺 H1/H3 受體合併阻斷可產生鼻腔減充血作用 |
| [10582116](https://pubmed.ncbi.nlm.nih.gov/10582116/) | 1999 | 前臨床動物實驗 | American Journal of Rhinology | 在貓的鼻充血模型中，以壓力及聲學鼻量測法評估鼻阻力與鼻腔幾何變化 |

---

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分許可證。許可證資料未載明劑型與核准適應症。

<!-- review:begin hk-lic-20261117-phenylpropanolamine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單一成分許可證，以下列出 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-phenylpropanolamine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-46548 | PROPALIN SYRUP 40MG/ML (VET) | 單一成分 | ALFAMEDIC LIMITED | 有效 |
| HK-32127 | SYNCOLDTAB-M TAB (YELLOW) | 複方 | SYNCO (H.K.) LIMITED | 有效 |
| HK-22813 | D.P.P SYRUP | 複方 | MARCHING PHARMACEUTICAL LIMITED | 有效 |
| HK-09487 | DIMAXIN SYRUP | 複方 | EUROPHARM LAB CO LTD | 有效 |
| HK-08611 | JEM C P P TAB | 複方 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

上表列出其中 5 張（共 34 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-phenylpropanolamine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Phenylpropanolamine 在資料中有 34 項註冊，其中 34 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | brompheniramine maleate; phenylephrine hydrochloride; phenylpropanolamine hydrochloride | 18 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; phenylephrine hydrochloride; phenylpropanolamine hydrochloride | 4 |
| 有效成分組合（註冊名單原文） | caffeine; chlorphenamine maleate; paracetamol; phenylephrine hydrochloride; phenylpropanolamine hydrochloride; salicylamide | 2 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; dextromethorphan hydrobromide; guaifenesin; phenylpropanolamine hydrochloride | 2 |
| 有效成分組合（註冊名單原文） | phenylpropanolamine (as hydrochloride) | 1 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; phenylpropanolamine hydrochloride | 1 |
| 有效成分組合（註冊名單原文） | 其餘 6 項 | 6 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 9 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 5 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 4 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 3 |
| 註冊證持有商 | UNIVERSAL PHARMACEUTICAL LABORATORIES, LIMITED | 3 |
| 註冊證持有商 | 其餘 8 項 | 10 |
| 製劑類別 | 複方 | 33 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 34 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-phenylpropanolamine-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病**（非仿單內容）：高血壓、肝衰竭、癲癇、失眠、慢性阻塞性肺病、腎臟病、胰臟炎、肝病、膽囊疾病、血小板低下、甲狀腺功能低下、消化性潰瘍、發炎性腸病、良性攝護腺增生、痛風、鐮狀細胞貧血、血友病、威爾森氏症等。
- **藥物交互作用**：共查得 100 筆，以下為主要者。
  - 重度：Bupropion、Lorcaserin、Diethylpropion、Phentermine
  - 中度：Epinephrine、Isometheptene，以及多種降血糖藥（如 Metformin、Acarbose、Pioglitazone、Canagliflozin、Dapagliflozin、Empagliflozin）
- **其他重要風險**：此藥因出血性中風風險，已在美國等市場被撤回或限制使用。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 「鼻腔疾病」大致是已核准適應症的重述，並非真正的新適應症，且缺乏臨床試驗。證據僅有一篇比較研究和兩篇動物實驗，等級為 L4。
- 出血性中風風險及廣泛的心血管禁忌，使效益風險比不利。

**若要推進需要：**
- 取得香港許可證的仿單，包含核准適應症、警語與禁忌症
- 取得詳細的作用機轉資料
- 釐清「鼻腔疾病」是否與現有適應症有實質差異
- 評估出血性中風風險，並與較安全的替代減充血劑比較

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單一成分許可證，以下列出 5 張。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1201535 (phenylpropanolamine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201535) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 34 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

