---
layout: default
title: Ephedrine
parent: 中證據等級 (L3-L4)
nav_order: 326
drugbank_id: DB01364
evidence_level: L4
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Ephedrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
description: "Ephedrine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L4）。香港藥劑製品註冊：416 張（有效 402 張）"
---

# Ephedrine
{: .fs-9 }

證據等級: **L4** | 預測適應症: **2** 個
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

## Ephedrine: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Ephedrine（麻黃素）是擬交感神經藥物，原本用於過敏性鼻炎、血管運動性鼻炎、咽炎、感冒等上呼吸道相關症狀。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，但目前**沒有臨床試驗**，僅有 **2 篇**較舊或品質有限的文獻，且此預測與既有適應症高度重疊，並非真正的新適應症。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 402 張／共 416 張） |
| 許可證數 | 416 張（有效 402 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ephedrine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「硫酸麻黃素（ephedrine sulfate）是一種擬交感神經胺，可直接作為α及β腎上腺素受體的促效劑，並間接促使交感神經元釋放正腎上腺素。直接活化α及β腎上腺素受體所產生的升壓作用，是透過動脈壓、心輸出量及周邊阻力的增加所介導。」英文原文："Ephedrine sulfate is a sympathomimetic amine that directly acts as an agonist at α- and β-adrenergic receptors and indirectly causes the release of norepinephrine from sympathetic neurons. Pressor effects by direct alpha- and beta-adrenergic receptor activation are mediated by increases in arterial pressures, cardiac output, and peripheral resistance."（[DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f)，版本日期 2024-09-16；查閱日期 2026-11-19）。根據一般藥理知識，Ephedrine 是間接作用為主、同時具直接 α/β 腎上腺素受體促效作用的擬交感神經藥物，可使鼻黏膜血管收縮、減輕充血與水腫。

鼻腔疾病與其原有的鼻炎、鼻咽炎等適應症在部位與病理上密切相關，因此機轉上合理。但也要注意，這個預測大部分與既有適應症重疊，並不是真正新穎的再利用方向，高分（0.999）很可能反映的正是與已知適應症的近似性。

另一個較低排名的預測是三叉神經自律神經性頭痛（分數 0.9934，機轉連結薄弱，且擬交感神經藥物可能誘發或加重頭痛、升高血壓，風險效益不利）。此預測僅有模型分數支持，證據等級為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [14211229](https://pubmed.ncbi.nlm.nih.gov/14211229/) | 1964 | 臨床試驗（與抗組織胺複方） | Svenska lakartidningen | 於鼻腔試驗 N-hydroxyethylpromethazine 與 ephedrine 的複方，無摘要可供判讀 |
| [11789239](https://pubmed.ncbi.nlm.nih.gov/11789239/) | 2000 | 初步臨床觀察 | Zhongguo Zhong xi yi jie he za zhi | 探討鼻炎噴劑治療慢性鼻炎的臨床效果；是否含 ephedrine 無法僅從標題確認，且可能無對照 |

這兩篇文獻證據力皆偏弱：一篇為 1960 年代的複方試驗，另一篇為可能無對照的初步觀察。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-14664 | EPHEDRINE SULPHATE INJ 30MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-20794 | EPHEDRINE NASAL DROPS 1% | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-39223 | EFMOL NASAL DROPS 1% | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-65424 | EPHEDRINE HYDROCHLORIDE SOLUTION FOR INJECTION 30MG/1ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |
| HK-23992 | MECODIN COUGH SYRUP | 複方 | LOYAL ADVANCE LIMITED | 有效 |

上表列出其中 5 張（共 416 張）。

<!-- licenses:end -->

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，包含注射劑、滴鼻劑、錠劑及咳嗽糖漿等多種產品。以上僅列出其中 5 張。

<!-- review:begin hk-lic-20261117-ephedrine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單方許可證，包含注射劑、滴鼻劑、錠劑及咳嗽糖漿等多種產品，無已註銷者。」。已更正：HK-47938 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-ephedrine-1 -->

<!-- review:begin hk-lf-20261225-ephedrine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ephedrine 在資料中有 416 項註冊，其中 402 項仍在現行名單，14 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | codeine phosphate; ephedrine hydrochloride; promethazine hydrochloride | 179 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; cocillana liquid extract; codeine phosphate; ephedrine hydrochloride; senega liquid extract; squill liquid extract | 42 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; codeine phosphate; ephedrine hydrochloride | 22 |
| 有效成分組合（註冊名單原文） | dextromethorphan hydrobromide; ephedrine hydrochloride; promethazine hydrochloride | 20 |
| 有效成分組合（註冊名單原文） | ammonium chloride; chlorphenamine maleate; codeine phosphate; ephedrine hydrochloride | 20 |
| 有效成分組合（註冊名單原文） | ammonium chloride; chlorphenamine maleate; ephedrine hydrochloride; ethylmorphine hydrochloride; ipecacuanha liquid extract | 14 |
| 有效成分組合（註冊名單原文） | 其餘 42 項 | 105 |
| 註冊證持有商 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 82 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 72 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 64 |
| 註冊證持有商 | LOYAL ADVANCE LIMITED | 32 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 29 |
| 註冊證持有商 | 其餘 21 項 | 123 |
| 製劑類別 | 複方 | 393 |
| 製劑類別 | 單一成分 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 402 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ephedrine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來源為知識圖譜關聯，非仿單文字）：高血壓、充血性心衰竭、肝衰竭、肝病、腎病、癲癇、慢性阻塞性肺病、消化性潰瘍、胃潰瘍、焦慮症、精神疾病（含思覺失調類）、紫質症、甲狀腺功能低下、開角型青光眼、發炎性腸道疾病、胰臟炎、膽囊疾病、血小板低下等。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分主要者：
  - 重大 (Major)：Tramadol、Amitriptyline、Bupropion、Methylene blue
  - 中度 (Moderate)：Formoterol、Salbutamol、Arformoterol、Methylphenidate、Amphetamine、Atomoxetine、Atenolol、Acebutolol、Metformin 等
  - 輕微 (Minor)：Morphine、Ascorbic acid

仿單層級的警語與禁忌資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測的鼻腔疾病與既有適應症（鼻炎、鼻咽炎）高度重疊，不構成真正的新適應症；現有證據僅有兩篇薄弱文獻，無臨床試驗，證據等級 L4。
- 其他預測（三叉神經自律神經性頭痛）僅有模型分數支持，且風險效益不利。

**若要推進需要：**
- 取得香港衛生署核准的仿單，確認各產品的核准適應症、警語與禁忌
- 補充 DrugBank 的作用機轉資料
- 釐清此預測相對於現有適應症的實質新增價值，並進行系統性文獻回顧
- 針對高血壓、心血管疾病等族群擬定安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單方許可證，包含注射劑、滴鼻劑、錠劑及咳嗽糖漿等多種產品」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 402 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

