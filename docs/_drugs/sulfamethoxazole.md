---
layout: default
title: Sulfamethoxazole
parent: 僅模型預測 (L5)
nav_order: 839
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "SULFAMETHOXAZOLE"
predicted_indications: ["acute contagious conjunctivitis"]
description: "Sulfamethoxazole：預測新適應症為急性傳染性結膜炎 (acute contagious conjunctivitis)（證據等級 L5）。香港藥劑製品註冊：10 張（有效 10 張）"
---

# Sulfamethoxazole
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

## Sulfamethoxazole: 急性傳染性結膜炎 (acute contagious conjunctivitis)
{: .text-alpha }

## 一句話總結

Sulfamethoxazole（磺胺甲噁唑）是一種磺胺類抗菌藥，原本用於中耳炎、奴卡菌症、弓形蟲症、肺囊蟲症、志賀氏菌症等感染，原適應症清單中已包含結膜炎。
TxGNN 模型預測它可能對**急性傳染性結膜炎 (Acute Contagious Conjunctivitis)** 有效，
目前有 **0 個臨床試驗**和 **1 篇文獻**（回顧性世代研究）支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 急性傳染性結膜炎 (acute contagious conjunctivitis) |
| TxGNN 預測分數 | 0.9963 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Sulfamethoxazole 作用機轉（非官方翻譯）：「細菌二氫蝶酸合成酶抑制劑」。英文原文："Bacterial dihydropteroate synthase inhibitor"（[ChEMBL CHEMBL443 (sulfamethoxazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL443)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據一般藥理知識，Sulfamethoxazole 是磺胺類抗菌藥，抑制細菌的二氫蝶酸合成酶 (dihydropteroate synthase)，阻斷細菌葉酸合成；與 trimethoprim 合用時，可在連續兩個步驟上同時阻斷，產生協同效果。以上機轉說明來自一般藥理學，並非來自本報告所整理的資料。

急性傳染性結膜炎常由細菌引起（如流感嗜血桿菌、肺炎鏈球菌、金黃色葡萄球菌），因此抗菌機轉在生物學上合理。

需要注意：原適應症清單已包含「結膜炎」，所以這個預測更像是與既有用途重疊，而非真正的新適應症再利用。0.9963 的 TxGNN 分數僅是計算預測，不等於臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31788487](https://pubmed.ncbi.nlm.nih.gov/31788487/) | 2019 | 世代研究（回顧性） | Medical Hypothesis, Discovery & Innovation Ophthalmology Journal | 分析希臘西部兒童急性細菌性結膜炎的細菌學與抗生素感受性型態；該病通常以廣譜局部抗生素經驗性治療 |

此文獻為流行病學與感受性分析，摘要中未見直接評估 Sulfamethoxazole 療效的結論。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-43066 | CO-SEPTIC TAB | 複方 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-21598 | TRIMETRIN CAP | 複方 | VICKMANS LABORATORIES LTD | 有效 |
| HK-09295 | APO-SULFATRIM 400-80MG TAB | 複方 | HIND WING CO LTD | 有效 |
| HK-59021 | COBACIDE TAB | 複方 | VAST RESOURCES PHARMACEUTICAL LTD | 有效 |
| HK-65292 | DBL SULFAMETHOXAZOLE AND TRIMETHOPRIM CONCENTRATE FOR SOLUTION FOR INFUSION 400M… | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

以上為其中部分許可證，皆為複方；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261124b-sulfamethoxazole-1 -->

> **查核更正（2026-11-24）**：原文為「以上為 10 張有效許可證中的 5 張，均為單方許可證，無已註銷者。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-sulfamethoxazole-1 -->

<!-- review:begin hk-lf-20261225-sulfamethoxazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sulfamethoxazole 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sulfamethoxazole; trimethoprim | 10 |
| 註冊證持有商 | HOVID LIMITED | 2 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 1 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | VAST RESOURCES PHARMACEUTICAL LTD | 1 |
| 註冊證持有商 | 其餘 4 項 | 4 |
| 製劑類別 | 複方 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sulfamethoxazole-1 -->

## 安全性考量

- **禁忌症（來自知識圖譜的藥物－疾病禁忌關聯，非仿單文字）**：
  - 血液系統：血小板低下、嗜中性白血球低下、顆粒球缺乏症、葉酸缺乏性貧血、G6PD 缺乏症
  - 腎臟：腎臟疾病、腎衰竭、尿毒症、腎絲球腎炎
  - 肝膽：肝臟疾病、膽囊疾病
  - 代謝：紫質症（含遺傳性紫質症）、胱胺酸尿症、半乳糖血症、肝醣儲積症
  - 腸道：困難梭狀芽孢桿菌結腸炎、新生兒壞死性腸炎
  - 其他：輸尿管積膿
- **藥物交互作用**：共查詢到 100 筆。列出的樣本中，中度交互作用主要涉及：
  - 降血糖藥（Chlorpropamide、Glimepiride、Acetohexamide、Glipizide、Glyburide）
  - 各類胰島素（human、aspart、degludec、detemir、glargine、glulisine）
  - Balsalazide、Picosulfuric acid
  
  輕度交互作用包括 Famotidine、Clarithromycin、Dolasetron、Palonosetron、Cisapride、Granisetron。

其餘警語請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測的適應症與原適應症清單中的「結膜炎」重疊，並非真正的新用途，且目前沒有任何臨床試驗，僅有 1 篇與療效無直接關聯的流行病學文獻。
- TxGNN 高分只是模型預測；香港許可證缺少核准適應症文字，仿單安全性資料也尚未取得，無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署的仿單，確認核准適應症、警語與禁忌症
- 補充作用機轉資料（如 DrugBank）
- 確認眼科局部給藥的劑型與途徑是否可行（目前許可證劑型多未載明，且路徑相容性尚未評估）
- 蒐集 Sulfamethoxazole 用於結膜炎的直接療效證據（臨床試驗或感受性研究）
- 評估當地結膜炎病原菌對磺胺類藥物的抗藥性情形

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL443 (sulfamethoxazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL443) |
| 2026-11-24 | 「以上為 10 張有效許可證中的 5 張，均為單方許可證，無已註銷者。」→「以上為其中部分許可證，皆為複方；張數與有效張數見」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

