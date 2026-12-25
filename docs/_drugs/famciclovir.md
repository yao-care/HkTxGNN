---
layout: default
title: Famciclovir
parent: 僅模型預測 (L5)
nav_order: 362
evidence_level: L5
indication_count: 9
monitor_inn: "FAMCICLOVIR"
predicted_indications: ["post-infectious neuralgia", "sequela of COVID-19", "hepatitis C induced liver cirrhosis", "malignant pleural mesothelioma", "AIDS-related disorder", "malignant epithelioid mesothelioma", "chickenpox", "sarcomatoid mesothelioma", "malignant visceral pleura tumor"]
last_modified_at: 2026-11-24
description: "Famciclovir：預測新適應症為感染後神經痛 (post-infectious neuralgia)（證據等級 L5）。原適應症：帶狀皰疹"
---

# Famciclovir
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

## Famciclovir：從帶狀皰疹到感染後神經痛
{: .text-alpha }

## 一句話總結

Famciclovir 是口服抗疱疹病毒藥物，知識圖譜中記錄的原適應症為帶狀皰疹。
TxGNN 模型預測它可能對**感染後神經痛 (post-infectious neuralgia)** 有效，
但目前僅有 **1 個間接相關的臨床試驗**，且**沒有文獻**直接支持，證據屬於模型預測層級。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 帶狀皰疹（知識圖譜記錄；本報告所整理的香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 感染後神經痛 (post-infectious neuralgia) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Famciclovir 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Famciclovir 為抗 α 疱疹病毒藥物 penciclovir 的口服前驅藥。」英文原文："Famciclovir is an orally administered prodrug of the anti-alpha herpes viral agent penciclovir."（[DailyMed: famciclovir prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c44b8d2-3b70-4e8b-af03-2e917178f761)，版本日期 2026-11-13；查閱日期 2026-11-19）。根據已知資訊，famciclovir 是 penciclovir 的前驅藥，屬於針對疱疹病毒的核苷類似物抗病毒藥，其對水痘帶狀疱疹病毒 (VZV) 的作用在帶狀皰疹中已有臨床研究。

疱疹後神經痛是 VZV 再活化後最常見的併發症。若在急性期及早抑制病毒複製，理論上可能減少神經損傷，進而降低神經痛風險，但這個推論屬間接推測。

需要注意：目前唯一連結的試驗測試的是 oxycodone，而非 famciclovir，因此無法證明 famciclovir 能預防或治療神經痛。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03120962](https://clinicaltrials.gov/study/NCT03120962) | 非分期 (NA) | 未知 | 140 | 在帶狀皰疹急性期早期使用 oxycodone 以預防疱疹後神經痛；famciclovir 並非研究藥物，無法提供直接療效證據 |

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66386 | FAMICOL TABLETS 250MG | 單一成分 | LAFARGE CO., LIMITED | 有效 |
| HK-39905 | FAMVIR TAB 125MG | 單一成分 | PRUDENTLINK LIMITED | 有效 |
| HK-57504 | PMS-FAMCICLOVIR TAB 250MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-39023 | FAMVIR TAB 250MG | 單一成分 | PRUDENTLINK LIMITED | 有效 |
| HK-58557 | APO-FAMCICLOVIR TAB 125MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-famciclovir-1 -->

> **查核更正（2026-12-01）**：原文為「共 8 張許可證，以上列出 5 張主要許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-famciclovir-1 -->

<!-- review:begin hk-lf-20261225-famciclovir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Famciclovir 在資料中有 8 項註冊，其中 8 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | famciclovir | 8 |
| 註冊證持有商 | PRUDENTLINK LIMITED | 3 |
| 註冊證持有商 | HIND WING CO LTD | 3 |
| 註冊證持有商 | LAFARGE CO., LIMITED | 1 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 製劑類別 | 單一成分 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 8 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-famciclovir-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：腎臟疾病 (kidney disease)、輸尿管積膿 (pyoureter)
- **藥物交互作用**：資料庫共查得 84 筆，目前交互作用等級均為未知，例如 calcitriol、doxycycline、clotrimazole、pantoprazole、glimepiride、morphine、metformin 等。

其餘警語與禁忌資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何研究直接探討 famciclovir 用於感染後神經痛，唯一連結的試驗並未使用 famciclovir，故證據等級僅能判定為 L5。
- 機轉上雖有合理推測，但屬間接推論，不足以支持推進。

**若要推進需要：**
- 取得 famciclovir 的作用機轉資料與香港仿單（警語、禁忌、核准適應症）
- 搜尋或設計直接比較抗病毒治療與疱疹後神經痛發生率的臨床研究
- 評估腎功能不全族群的劑量與安全性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: famciclovir prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c44b8d2-3b70-4e8b-af03-2e917178f761) |
| 2026-12-01 | 「共 8 張，列 5 張」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 8 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

