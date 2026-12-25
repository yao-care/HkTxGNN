---
layout: default
title: Acitretin
parent: 中證據等級 (L3-L4)
nav_order: 22
evidence_level: L3
indication_count: 4
last_modified_at: 2026-11-24
description: "Acitretin：預測新適應症為痤瘡 (acne (disease))（證據等級 L3）。原適應症：資料未載明"
monitor_inn: "ACITRETIN"
predicted_indications: ["acne (disease)", "pediatric systemic lupus erythematosus", "fetal erythroblastosis", "familial cutaneous telangiectasia and oropharyngeal predisposition cancer syndrome"]
---

# Acitretin
{: .fs-9 }

證據等級: **L3** | 預測適應症: **4** 個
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

## Acitretin：從（原適應症未載明）到痤瘡（Acne）
{: .text-alpha }

## 一句話總結

Acitretin 是第二代口服維生素 A 類（retinoid）藥物，香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但本次整理的資料中未載明其核准適應症。
TxGNN 模型預測它可能對**痤瘡 (acne)** 有效，目前有 **1 個臨床試驗**和 **18 篇文獻**，但這些證據主要針對化膿性汗腺炎（又稱反常性痤瘡，acne inversa），並非尋常痤瘡，因此支持力道有限。

<!-- review:begin hk-lic-20261201s-acitretin-1 -->

> **查核更正（2026-12-01）**：原文為「Acitretin 是第二代口服維生素 A 類（retinoid）藥物，在香港已有 6 張有效許可證，但本次整理的資料中未載明其核准適應症。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-acitretin-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 痤瘡 (acne (disease)) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L3 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold（列為研究問題） |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Acitretin 作用機轉（非官方翻譯）：「類視色素受體促效劑」。英文原文："Retinoid receptor agonist"（[ChEMBL CHEMBL1131 (acitretin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1131)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Acitretin 屬於第二代口服 retinoid，可調節角質細胞的分化與增生，並具有抗發炎作用。這些作用與毛囊角化異常及發炎有關，機轉上與痤瘡有可能的關聯。

不過，Acitretin 直接抑制皮脂腺的活性比 isotretinoin 弱，而 isotretinoin 才是治療嚴重痤瘡的主力藥物。現有證據多數來自化膿性汗腺炎（HS，又稱 acne inversa）。TxGNN 預測的「acne」可能與 acne inversa 混淆，因此是否適用於尋常痤瘡仍不確定。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT07708480](https://clinicaltrials.gov/study/NCT07708480) | Phase 4 | 完成 | 70 | 比較 apremilast 與 acitretin 治療中重度化膿性汗腺炎，主要指標為 IHS4 分數，為間接證據，結果尚未確認 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25640693](https://pubmed.ncbi.nlm.nih.gov/25640693/) | 2015 | 指引 | J Eur Acad Dermatol Venereol | 歐洲化膿性汗腺炎/反常性痤瘡治療指引 |
| [40888828](https://pubmed.ncbi.nlm.nih.gov/40888828/) | 2025 | 系統性回顧 | Am J Clin Dermatol | 掌蹠膿疱症的種族差異 |
| [28476075](https://pubmed.ncbi.nlm.nih.gov/28476075/) | 2017 | 系統性回顧（Cochrane） | Cochrane Database Syst Rev | 盤狀紅斑性狼瘡的藥物治療 |
| [29234829](https://pubmed.ncbi.nlm.nih.gov/29234829/) | 2018 | Review | Hautarzt | 反常性痤瘡的藥物治療 |
| [41692081](https://pubmed.ncbi.nlm.nih.gov/41692081/) | 2026 | Review | Clin Dermatol | 維生素 A 與 retinoid 在皮膚科的應用，涵蓋 acitretin |
| [9074840](https://pubmed.ncbi.nlm.nih.gov/9074840/) | 1997 | Review | Drugs | retinoid 在皮膚科的使用現況與未來潛力，含嚴重痤瘡 |
| [8573927](https://pubmed.ncbi.nlm.nih.gov/8573927/) | 1995 | Review | Dermatology | retinoid 與皮脂腺活性，討論新型口服 retinoid 的抗痤瘡效果能否預測 |
| [11586072](https://pubmed.ncbi.nlm.nih.gov/11586072/) | 2001 | Review | Skin Pharmacol Appl Skin Physiol | retinoid 未來可受益的皮膚科適應症 |
| [12080949](https://pubmed.ncbi.nlm.nih.gov/12080949/) | 2002 | 病例報告 | Cutis | 結節囊腫型痤瘡合併化膿性汗腺炎，以 acitretin 治療 |
| [20874789](https://pubmed.ncbi.nlm.nih.gov/20874789/) | 2011 | 臨床研究 | Br J Dermatol | acitretin 治療化膿性汗腺炎的長期結果 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-39193 | NEOTIGASON CAP 10MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-39194 | NEOTIGASON CAP 25MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-68898 | ZETIN CAPSULES 10MG | 單一成分 | UNITED ITALIAN CORP (HK) LTD | 有效 |
| HK-68899 | ZETIN CAPSULES 25MG | 單一成分 | UNITED ITALIAN CORP (HK) LTD | 有效 |
| HK-66608 | SORIF CAPSULES 10MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-acitretin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Acitretin 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | acitretin | 6 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 2 |
| 註冊證持有商 | UNITED ITALIAN CORP (HK) LTD | 2 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 2 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-acitretin-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共有 100 筆交互作用，以下為主要項目：
  - **重大 (Major)**：Doxycycline、Minocycline、Tetracycline（四環黴素類）、Vitamin A
  - **中度 (Moderate)**：Acetohexamide、Chlorpropamide、Glimepiride、Glipizide、Glyburide、Tolazamide、Tolbutamide（降血糖磺醯脲類）、Naltrexone
- **知識圖譜標示的潛在禁忌疾病**（來自知識圖譜關聯，非仿單內容）：肝衰竭、藥物性肝損傷、胰臟炎、糖尿病與酮酸中毒、高三酸甘油脂血症、低 α 脂蛋白血症、焦慮與神經症、情緒低落症、物質濫用/依賴、肥胖、假性腦瘤、顱內高壓、視覺障礙與失明、夜盲症、骨質增生。
- 其他警語與禁忌症請參考原廠仿單。Acitretin 的致畸胎性極強，懷孕期間禁用（資料中的分析亦指出此點）。

---

## 結論與下一步

**決策：Hold（列為研究問題）**

**理由：**
- 現有證據多針對化膿性汗腺炎，而非尋常痤瘡，且唯一的臨床試驗屬間接證據。TxGNN 的「acne」標籤可能與 acne inversa 混淆。
- 痤瘡已有 isotretinoin 等更成熟的選擇，而 Acitretin 具有致畸胎性與長滯留時間等重大安全風險，貿然推進風險效益比不明。

**若要推進需要：**
- 釐清預測對象是尋常痤瘡還是化膿性汗腺炎，若是後者，可重新定位為化膿性汗腺炎的再利用評估。
- 補充作用機轉資料，並取得香港仿單的警語、禁忌症與核准適應症。
- 針對尋常痤瘡設計或尋找 Acitretin 的對照試驗證據。
- 建立育齡女性的避孕與妊娠監測計畫，並評估肝功能、血脂與骨骼的監測方案。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-12-01 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1131 (acitretin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1131) |
| 2026-12-01 | 「已有 6 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

