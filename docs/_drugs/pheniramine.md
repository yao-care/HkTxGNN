---
layout: default
title: Pheniramine
parent: 僅模型預測 (L5)
nav_order: 687
drugbank_id: DB01620
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Pheniramine"
predicted_indications: ["nasal cavity disease"]
description: "Pheniramine：預測新適應症為Nasal cavity disease（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Pheniramine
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

## Pheniramine: Nasal cavity disease
{: .text-alpha }

## 一句話總結

Pheniramine 是第一代 H1 受體拮抗劑（抗組織胺），原本用於過敏性鼻炎、蕁麻疹、血管性水腫及感冒相關症狀。
此預測與既有適應症高度重疊，較像是現有用途的再確認，而非真正的新用途。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Nasal cavity disease |
| TxGNN 預測分數 | 0.9928 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Pheniramine 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Pheniramine 屬於第一代 H1 受體拮抗劑，透過阻斷 H1 受體，緩解組織胺引起的蕁麻疹與搔癢，機轉上適用於過敏性蕁麻疹。

過敏性蕁麻疹與 Pheniramine 已知的適應症（蕁麻疹、血管性水腫、過敏性鼻炎）在病理機轉上同屬組織胺介導的過敏反應。因此「過敏性蕁麻疹」較接近既有適應症的重述，而非真正的藥物再利用。

需要注意的是，檢索到的文獻並未提供支持療效的直接證據（詳見下方文獻證據），因此這個預測目前只有模型分數與機轉推論作為依據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [1] [2859711](https://pubmed.ncbi.nlm.nih.gov/2859711/) | 1985 | Review | Zeitschrift fur Hautkrankheiten | 回顧 Astemizole（另一種抗組織胺）的 39 項試驗、逾 2,300 名患者，顯示其對慢性蕁麻疹等有效；內容主要針對 Astemizole，非 Pheniramine |
| [2] [40324831](https://pubmed.ncbi.nlm.nih.gov/40324831/) | 2025 | Case report | Indian J Pharmacol | 靜脈注射 Pheniramine 與 Hydrocortisone 併用後發生意識喪失的嚴重不良事件 |
| [3] [40125237](https://pubmed.ncbi.nlm.nih.gov/40125237/) | 2025 | Case report | Cureus | 多重藥物過敏症候群患者對 Pheniramine 產生立即型過敏反應 |
| [4] [16854350](https://pubmed.ncbi.nlm.nih.gov/16854350/) | 2006 | Case report | Allergol Immunopathol | 松毛蟲引起的嚴重顏面水腫，表現類似過敏反應，與 Pheniramine 療效無直接關係 |

> 表中編號僅為排列順序，PMID 以連結文字為準。上述文獻均未直接證實 Pheniramine 對過敏性蕁麻疹的療效，其中兩篇反而是 Pheniramine 相關的不良反應報告。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67341 | REDISIL EYE DROPS | 複方 | WELL FAVOURED LTD | 有效 |
| HK-17005 | NAPHCON-A OPHTH SOLN | 複方 | ALCON HONG KONG LTD | 有效 |
| HK-50058 | FORTOLIN NITE TAB | 複方 | FORTUNE PHARMACAL COMPANY LIMITED | 有效 |
| HK-51135 | NAZORIN EYE DROPS | 複方 | WELL FAVOURED LTD | 有效 |
| HK-66127 | FORTOLIN DAY & NIGHT TABLETS | 複方 | FORTUNE PHARMACAL COMPANY LIMITED | 有效 |

<!-- licenses:end -->

含本藥成分的許可證皆為複方（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），品項包含眼用製劑與口服錠劑。

<!-- review:begin hk-lic-20261124b-pheniramine-1 -->

> **查核更正（2026-12-01）**：原文為「5 張許可證皆為有效的單一成分許可證，品項包含眼用製劑與口服錠劑。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-pheniramine-1 -->

---

<!-- review:begin hk-lf-20261225-pheniramine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pheniramine 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | naphazoline hydrochloride; pheniramine maleate | 3 |
| 有效成分組合（註冊名單原文） | paracetamol; pheniramine maleate | 1 |
| 有效成分組合（註冊名單原文） | caffeine; paracetamol; pheniramine maleate | 1 |
| 註冊證持有商 | WELL FAVOURED LTD | 2 |
| 註冊證持有商 | FORTUNE PHARMACAL COMPANY LIMITED | 2 |
| 註冊證持有商 | ALCON HONG KONG LTD | 1 |
| 製劑類別 | 複方 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pheniramine-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自藥物－疾病關聯資料，並非仿單原文，需以仿單核實）：
  - 心血管與代謝：高血壓、糖尿病、糖尿病酮酸中毒、高血糖、甲狀腺功能低下（含黏液水腫、先天性甲狀腺功能低下）
  - 肝腎與消化：肝衰竭、肝病、腎臟病、胰臟炎、膽囊疾病、胃潰瘍、消化性潰瘍、胃炎、發炎性腸道疾病
  - 神經精神：癲癇、失眠、精神疾病（含思覺失調類疾患）
  - 呼吸與泌尿：慢性阻塞性肺病 (COPD)、支氣管炎、良性攝護腺肥大、膿輸尿管
  - 其他：血小板減少症、疱疹樣皮膚炎
- **文獻中的安全訊號**：有 Pheniramine 靜脈注射後意識喪失，以及對 Pheniramine 本身產生立即型過敏反應的病例報告。

其餘警語、禁忌症與藥物交互作用資料，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 原廠仿單的警語與禁忌症資料尚未取得，安全性評估無法進行。

**若要推進需要：**
- 取得香港衛生署核准的仿單，確認警語、禁忌症與核准適應症文字
- 補齊作用機轉資料（可查詢 DrugBank）
- 檢索 Pheniramine 用於蕁麻疹的直接臨床研究（RCT 或觀察性研究）
- 釐清此預測是否有超出現有適應症的新價值；若沒有，可考慮改評估其他預測（例如鼻腔疾病、急性喉咽炎），但這兩項目前也僅有模型預測（L5）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「5 張許可證皆為有效的單一成分許可證，品項包含眼用製劑與口服錠劑。」→「含本藥成分的許可證皆為複方（張數與有效張數見本頁」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

