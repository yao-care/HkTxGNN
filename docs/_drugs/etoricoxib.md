---
layout: default
title: Etoricoxib
parent: 僅模型預測 (L5)
nav_order: 354
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Etoricoxib：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：目前許可證資料未載明核准適應症"
monitor_inn: "Etoricoxib"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease", "headache disorder", "trigeminal autonomic cephalalgia"]
---

# Etoricoxib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Etoricoxib：從 COX-2 抗發炎止痛適應症到偏頭痛
{: .text-alpha }

## 一句話總結

Etoricoxib 是選擇性 COX-2 抑制劑，香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，分數很高。
但目前**沒有臨床試驗**，只有 1 篇相關綜述，直接證據極少，屬於模型預測階段。

<!-- review:begin hk-lic-20261117-etoricoxib-1 -->

> **查核更正（2026-11-24）**：原文為「Etoricoxib 是選擇性 COX-2 抑制劑，在香港已有 20 張有效許可證。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-etoricoxib-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前許可證資料未載明核准適應症 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 68 張／共 68 張） |
| 許可證數 | 68 張（有效 68 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Etoricoxib 作用機轉（非官方翻譯）：「環氧合酶-2 抑制劑」。英文原文："Cyclooxygenase-2 inhibitor"（[ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Etoricoxib 是選擇性 COX-2 抑制劑，可減少前列腺素 E2（PGE2）的合成。藥理資料顯示其臨床用途包括類風濕性關節炎、骨關節炎、慢性下背痛、僵直性脊椎炎、急性疼痛與痛風。

PGE2 與偏頭痛中的三叉神經血管敏感化及神經性發炎有關，因此 COX-2 抑制在機轉上有合理性。另有一項大鼠三叉神經節的前臨床研究（PMID 29209105）探討 NSAIDs 對 CGRP 與 PGE2 釋放的影響，但該研究對應的是「偏頭痛易感性」這個遺傳概念，不是可直接治療的臨床疾病，且不屬於臨床證據。

需要強調：高 TxGNN 分數只是模型預測，並非療效證明。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下表為與「偏頭痛」預測直接連結的文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42841395](https://pubmed.ncbi.nlm.nih.gov/42841395/) | 2026 | Review | Pain management | 齋戒期間（齋月）誘發頭痛的範圍性綜述，並未檢驗 etoricoxib |

**補充：相關頭痛類疾病的文獻（非偏頭痛本身）**

在較廣義的「頭痛疾患」預測中，有以下個案層級的證據：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35277974](https://pubmed.ncbi.nlm.nih.gov/35277974/) | 2022 | 病例系列/觀察性 | Headache | Etoricoxib 與 celecoxib 對 indomethacin 反應型頭痛有效，可減少腸胃道副作用 |
| [36893522](https://pubmed.ncbi.nlm.nih.gov/36893522/) | 2023 | 病例報告 | Clin Neurol Neurosurg | 2 位次發性咳嗽頭痛患者對 etoricoxib 有反應 |
| [17883876](https://pubmed.ncbi.nlm.nih.gov/17883876/) | 2007 | 病例報告 | J Med Case Rep | Etoricoxib 用於治療特發性刺痛性頭痛 |
| [18171381](https://pubmed.ncbi.nlm.nih.gov/18171381/) | 2008 | 病例報告/系列 | Eur J Neurol | 原發性刺痛性頭痛可能對 etoricoxib 有反應 |
| [25229174](https://pubmed.ncbi.nlm.nih.gov/25229174/) | 2014 | 病例報告（不良事件） | Clin Neuropharmacol | 可逆性腦血管收縮症候群可能由 etoricoxib 誘發（安全性警訊） |

---

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證。目前資料未提供劑型與核准適應症。

<!-- review:begin hk-lic-20261117-etoricoxib-2 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效單方許可證，以下列出 5 張主要許可證。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-etoricoxib-2 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51227 | ARCOXIA TAB 60MG | 單一成分 | ORGANON HONG KONG LIMITED | 有效 |
| HK-65906 | EUROXIA TABLETS 90MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-66070 | ETORICOXIB FARMOZ TABLETS 120MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-65575 | ETOXIB TABLETS 90MG | 單一成分 | SINO PACIFIC PHARMA COMPANY LIMITED | 有效 |
| HK-66165 | ETORICOXIB STADA TABLETS 120MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 68 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-etoricoxib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Etoricoxib 在資料中有 68 項註冊，其中 68 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | etoricoxib | 68 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 20 |
| 註冊證持有商 | TRENTON-BOMA LTD | 4 |
| 註冊證持有商 | ORGANON HONG KONG LIMITED | 4 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 4 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 4 |
| 註冊證持有商 | 其餘 12 項 | 32 |
| 製劑類別 | 單一成分 | 68 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 68 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-etoricoxib-1 -->

## 安全性考量

- **藥物交互作用**：目前僅有藥理層面的資料，顯示其作用標的為 COX-2（PTGS2），無具體藥物交互作用分級。
- **文獻中的安全訊號**：
  - 病例報告顯示，etoricoxib 合併 telmisartan 與高鉀飲食，曾引發危及生命的高血鉀與急性腎功能異常（PMID 21373319）。
  - 病例報告指出可能誘發可逆性腦血管收縮症候群（PMID 25229174）。
  - COX-2 抑制劑一般與心血管及腎臟風險、體液滯留相關，使用前須評估。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛預測僅有模型分數與機轉合理性，沒有臨床試驗，也沒有直接檢驗 etoricoxib 的偏頭痛文獻，證據等級為 L5。
- 在廣義頭痛疾患（如 indomethacin 反應型頭痛、刺痛性頭痛）中有個案層級的正向報告，值得作為研究問題，但仍不足以支持臨床推進，且需考量心血管、腎臟與腦血管的安全風險。

**若要推進需要：**
- 系統性文獻回顧，檢索 etoricoxib 或 COX-2 抑制劑用於偏頭痛的臨床研究。
- 取得香港原廠仿單，確認核准適應症、警語與禁忌症。
- 補充詳細的作用機轉資料（DrugBank）。
- 設計小規模探索性試驗，並建立心血管、腎功能與血鉀的安全監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「Etoricoxib 是選擇性 COX-2 抑制劑，在香港已有 20 張有效許可」→「Etoricoxib 是選擇性 COX-2 抑制劑，香港含本」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-24 | 「香港共有 20 張有效單方許可證，以下列出 5 張主要許可證。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 68 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

