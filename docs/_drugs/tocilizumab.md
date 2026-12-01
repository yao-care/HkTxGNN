---
layout: default
title: Tocilizumab
parent: 僅模型預測 (L5)
nav_order: 886
evidence_level: L5
indication_count: 5
monitor_inn: "TOCILIZUMAB"
predicted_indications: ["ankylosing spondylitis", "hypermobility of coccyx", "inflammatory spondylopathy", "Kummell disease", "vertebral disease"]
last_modified_at: 2026-11-24
description: "Tocilizumab：預測新適應症為僵直性脊椎炎 (ankylosing spondylitis)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Tocilizumab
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

## Tocilizumab: 僵直性脊椎炎 (ankylosing spondylitis)
{: .text-alpha }

## 一句話總結

Tocilizumab 是一種介白素-6 受體（IL-6R）單株抗體，屬於生物製劑。
TxGNN 模型預測它可能對**僵直性脊椎炎 (ankylosing spondylitis)** 有效，但兩項隨機對照試驗（BUILDER-1 與 BUILDER-2）並未顯示療效，目前沒有研究支持這個方向，證據等級為 **L5**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 僵直性脊椎炎 (ankylosing spondylitis) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tocilizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tocilizumab 產品可與可溶性及膜結合型 IL-6 受體（sIL-6R 及 mIL-6R）結合，並已證實可抑制經由這些受體介導的 IL-6 訊息傳遞。IL-6 是一種多效性促發炎細胞激素，由多種細胞類型產生，包括 T 細胞及 B 細胞、淋巴球、單核球及纖維母細胞。」英文原文："Tocilizumab products bind to both soluble and membrane-bound IL-6 receptors (sIL-6R and mIL-6R), and have been shown to inhibit IL-6-mediated signaling through these receptors. IL-6 is a pleiotropic pro-inflammatory cytokine produced by a variety of cell types including T- and B-cells, lymphocytes, monocytes and fibroblasts."（[DailyMed: Avtozma (tocilizumab) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=581c288f-8015-40ef-a4c3-683c96db193d)，版本日期 2026-10-20；查閱日期 2026-11-19）。就已知的藥物類別而言，tocilizumab 阻斷 IL-6 受體訊號傳遞。IL-6 與脊椎關節炎的軸性發炎及骨代謝有關，因此機轉上有一定合理性。

然而，這個機轉推論並未獲得臨床結果支持。兩項針對僵直性脊椎炎的 3 期試驗皆提前終止，且已發表的隨機對照試驗分析（BUILDER-1 與 BUILDER-2）未顯示療效。整體文獻也普遍認為 IL-6 阻斷在僵直性脊椎炎的效果不如 TNF 與 IL-17 抑制劑。因此，這個預測目前只能視為待驗證的假說。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01209689](https://clinicaltrials.gov/study/NCT01209689) | Phase 3 | 提前終止 | 113 | 安慰劑對照，用於 TNF 拮抗劑反應不佳的僵直性脊椎炎，比較 tocilizumab 8 mg/kg、4 mg/kg 與安慰劑 |
| [NCT01209702](https://clinicaltrials.gov/study/NCT01209702) | Phase 2/3 | 提前終止 | 306 | 安慰劑對照，用於 NSAID 治療失敗且未使用過 TNF 拮抗劑的僵直性脊椎炎 |
| [NCT01965132](https://clinicaltrials.gov/study/NCT01965132) | 不適用 | 招募中 | 10000 | 韓國生物製劑登錄研究，僅提供真實世界安全性背景，非療效試驗 |
| [NCT07138898](https://clinicaltrials.gov/study/NCT07138898) | Phase 2 | 招募中 | 80 | 風濕病患者肩關節置換術前後免疫抑制劑管理，並非針對僵直性脊椎炎療效 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23765873](https://pubmed.ncbi.nlm.nih.gov/23765873/) | 2014 | RCT | Annals of the Rheumatic Diseases | BUILDER-1 與 BUILDER-2 評估 tocilizumab 在僵直性脊椎炎的短期症狀療效，未顯示獲益 |
| [26986130](https://pubmed.ncbi.nlm.nih.gov/26986130/) | 2016 | 系統性回顧 | Medicine | 僵直性脊椎炎各生物製劑的網絡統合分析 |
| [36260501](https://pubmed.ncbi.nlm.nih.gov/36260501/) | 2022 | 系統性回顧 | RMD Open | 為 IL-6 路徑抑制劑共識聲明提供的系統性文獻回顧 |
| [31852268](https://pubmed.ncbi.nlm.nih.gov/31852268/) | 2020 | 系統性回顧 | Expert Review of Clinical Immunology | 發炎性關節炎使用生物製劑與傳統藥物的感染風險比較 |
| [33981717](https://pubmed.ncbi.nlm.nih.gov/33981717/) | 2021 | 病例報告 | Frontiers in Medicine | 兩例僵直性脊椎炎合併 AA 類澱粉變性使用 tocilizumab 後改善 |
| [22452603](https://pubmed.ncbi.nlm.nih.gov/22452603/) | 2012 | 回顧 | Inflammation & Allergy Drug Targets | 簡述在僵直性脊椎炎中拮抗 IL-6 的角色 |
| [22450391](https://pubmed.ncbi.nlm.nih.gov/22450391/) | 2012 | 回顧 | Current Opinion in Rheumatology | TNF 抑制劑無效的僵直性脊椎炎之替代治療 |
| [25488787](https://pubmed.ncbi.nlm.nih.gov/25488787/) | 2014 | 回顧 | Best Practice & Research Clinical Rheumatology | 脊椎關節炎 TNF-α 阻斷以外的治療 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59200 | ACTEMRA CONC FOR SOLN FOR INFUSION 400MG/20ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-63771 | ACTEMRA SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 162MG/0.9ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-59202 | ACTEMRA CONC FOR SOLN FOR INFUSION 80MG/4ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-59201 | ACTEMRA CONC FOR SOLUTION FOR INF 200MG/10ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，其中標示為嚴重（Major）的有 deferiprone；中度（Moderate）包括 warfarin、apixaban、rivaroxaban、simvastatin、rosuvastatin、hydroxychloroquine、chloroquine、lidocaine 等。使用時需留意併用藥物，尤其是抗凝血劑與他汀類藥物。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
兩項針對僵直性脊椎炎的 3 期試驗皆提前終止，隨機對照試驗分析未顯示療效，且沒有研究支持此適應症，證據等級為 L5。儘管 TxGNN 分數很高，目前不建議推進。

**若要推進需要：**
- 提出 IL-6 阻斷在僵直性脊椎炎中的新機轉證據，說明為何先前試驗未見療效
- 重新檢視 BUILDER-1 與 BUILDER-2 的終止原因及完整結果，並評估是否存在特定可受益的亞群
- 取得詳細的作用機轉資料與原廠仿單中的警語及禁忌症
- 與 TNF、IL-17 抑制劑等現行標準治療比較其定位

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Avtozma (tocilizumab) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=581c288f-8015-40ef-a4c3-683c96db193d) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

