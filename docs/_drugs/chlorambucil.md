---
layout: default
title: Chlorambucil
parent: 僅模型預測 (L5)
nav_order: 184
evidence_level: L5
indication_count: 5
monitor_inn: "CHLORAMBUCIL"
predicted_indications: ["ALK-positive large B-cell lymphoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "small cell lung carcinoma"]
last_modified_at: 2026-11-24
description: "Chlorambucil：預測新適應症為ALK-positive large B-cell lymphoma（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Chlorambucil
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Chlorambucil: ALK-positive large B-cell lymphoma
{: .text-alpha }

## 一句話總結

Chlorambucil 是一種烷化劑，知識圖譜中記錄的原有用途為何杰金氏淋巴瘤、濾泡性淋巴瘤、急性淋巴母細胞白血病等血液惡性腫瘤。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | ALK-positive large B-cell lymphoma |
| TxGNN 預測分數 | 0.9961 |
| 證據等級 | L5（無直接研究此亞型的試驗或文獻） |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Chlorambucil 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Chlorambucil 是一種芳香族氮芥衍生物，屬於烷化劑。Chlorambucil 會干擾 DNA 複製，並經由細胞質 p53 的蓄積及隨後活化 Bax（一種細胞凋亡促進因子）而誘導細胞凋亡。」英文原文："Chlorambucil, an aromatic nitrogen mustard derivative, is an alkylating agent. Chlorambucil interferes with DNA replication and induces cellular apoptosis via the accumulation of cytosolic p53 and subsequent activation of Bax, an apoptosis promoter."（[DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213)，版本日期 2025-01-08；查閱日期 2026-11-19）。根據已知資訊，Chlorambucil 屬於烷化劑類，透過 DNA 烷化發揮細胞毒性，在多種 B 細胞惡性腫瘤中已有使用經驗，機轉上可能適用於慢性淋巴球性白血病。

此分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據。唯一檢索到的文獻是 2003 年討論 CLL 風險適應性治療的綜述，並未提供此疾病的療效數據，因此不能視為直接證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [12577769](https://pubmed.ncbi.nlm.nih.gov/12577769/) | 2003 | Review | Nederlands tijdschrift voor geneeskunde | 指出 CLL 有前生發中心型（免疫球蛋白可變區基因未突變）等亞型，主張依風險調整治療；屬間接證據，無此亞型的 Chlorambucil 療效數據 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-03789 | LEUKERAN TAB 2MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（烷化劑，氮芥類衍生物） |
| 骨髓抑制風險 | 高（知識圖譜記錄的禁忌關聯包括血小板低下、嗜中性白血球低下、白血球低下、貧血） |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 全血球計數（CBC）、肝腎功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：癲癇、血小板低下、腎病症候群、嗜中性白血球低下、顆粒球缺乏症、貧血、間質性肺病、藥物性肝損傷、白血球低下、淋巴球低下、肺纖維化、急性白血病等。
- **藥物交互作用**：共查得 100 筆，以下為部分重點：
  - 嚴重（Major）：Deferiprone、Samarium (153Sm) lexidronam
  - 中度（Moderate）：Amphotericin B（含脂質體等劑型）、Palifermin、Strontium chloride Sr-89、Mercaptopurine、Roflumilast、Chloramphenicol
  - 輕度（Minor）：Levofloxacin
- 文獻另提示治療相關的續發性惡性腫瘤風險。

完整警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究直接針對此 CLL/SLL 亞型評估 Chlorambucil，僅有間接的綜述，證據等級為 L5；高分主要反映模型與母疾病的相近性。
- 此預測屬於既有疾病的亞型，並非明確的新適應症，且現行 CLL 治療已有更新的標靶藥物。

**若要推進需要：**
- 取得 Chlorambucil 的作用機轉資料
- 取得香港許可證的核准適應症文字與仿單警語、禁忌症
- 蒐集 IGHV 未突變亞型使用 Chlorambucil 的亞群分析或比較研究
- 與現行標準治療比較療效與安全性，並制定血液學監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

