---
layout: default
title: Antazoline
parent: 僅模型預測 (L5)
nav_order: 66
drugbank_id: DB08799
evidence_level: L5
indication_count: 3
monitor_inn: "Antazoline"
predicted_indications: ["recalcitrant atopic dermatitis", "IgE responsiveness, atopic", "nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Antazoline：預測新適應症為頑固性異位性皮膚炎 (recalcitrant atopic dermatitis)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Antazoline
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Antazoline：抗組織胺（H1 受體拮抗劑）→ 頑固性異位性皮膚炎 (recalcitrant atopic dermatitis)
{: .text-alpha }

## 一句話總結

Antazoline 是一種抗組織胺類藥物，在香港以眼藥水形式上市。
TxGNN 模型預測它可能對**頑固性異位性皮膚炎 (recalcitrant atopic dermatitis)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 頑固性異位性皮膚炎 (recalcitrant atopic dermatitis) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Antazoline 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL1200550 (antazoline phosphate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200550)，CC BY-SA 3.0；查閱日期 2026-12-01）。Antazoline 屬於第一代 H1 抗組織胺類藥物，主要透過阻斷組織胺受體來緩解過敏相關症狀。

組織胺確實會造成異位性皮膚炎的搔癢，因此從搔癢症狀的角度，這個預測有一定的連結。但抗組織胺藥物對異位性皮膚炎整體的療效有限。頑固性疾病主要由第二型發炎反應（IL-4/IL-13）與皮膚屏障功能異常所驅動，這些並非 H1 阻斷所能處理。

整體而言，機轉上的契合度偏弱。此預測目前僅來自模型分數，沒有臨床資料佐證，應視為假說層級。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61047 | ALLERGOPOS EYE DROPS | 複方 | REICH PHARM LIMITED | 有效 |
| HK-51055 | OPSA-HIS STERILE EYE DROPS | 複方 | NIDOWAY INVESTMENT LTD | 有效 |

<!-- licenses:end -->

上表許可證皆為複方製劑（antazoline 與 tetryzoline），狀態見表中「狀態」欄。

<!-- review:begin hk-lic-20261124b-antazoline-1 -->

> **查核更正（2026-11-24）**：原文為「兩張許可證目前皆為有效狀態，均為單一成分製劑。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-antazoline-1 -->

<!-- review:begin hk-lf-20261225-antazoline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Antazoline 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | antazoline phosphate; tetryzoline hydrochloride | 1 |
| 有效成分組合（註冊名單原文） | antazoline hydrochloride; tetryzoline hydrochloride | 1 |
| 註冊證持有商 | REICH PHARM LIMITED | 1 |
| 註冊證持有商 | NIDOWAY INVESTMENT LTD | 1 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-antazoline-1 -->

## 安全性考量

- **需留意的疾病族群**（來自藥物與疾病的禁忌關聯，並非仿單原文）：高血壓、心血管疾病、糖尿病與高血糖、消化性潰瘍、良性攝護腺肥大、膀胱頸阻塞、甲狀腺機能亢進、隅角閉鎖型青光眼與高眼壓、眼部感染。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- 抗組織胺對頑固性異位性皮膚炎的機轉契合度弱，且現有劑型為眼藥水，與皮膚疾病的給藥途徑也不相符。

**若要推進需要：**
- 取得 Antazoline 的作用機轉資料
- 取得香港仿單的警語與禁忌資料
- 評估給藥途徑的可行性（現有僅眼用劑型）
- 找到支持此適應症的臨床或前臨床研究，再重新評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「兩張許可證目前皆為有效狀態，均為單一成分製劑。」→「上表許可證皆為複方製劑（antazoline 與 tetry」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200550 (antazoline phosphate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200550) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

