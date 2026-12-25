---
layout: default
title: Beclomethasone Dipropionate
parent: 僅模型預測 (L5)
nav_order: 97
evidence_level: L5
indication_count: 1
monitor_inn: "BECLOMETHASONE DIPROPIONATE"
predicted_indications: ["atopic eczema"]
last_modified_at: 2026-11-24
description: "Beclomethasone Dipropionate：預測新適應症為異位性皮膚炎 (atopic eczema)（證據等級 L5）。香港藥劑製品註冊：22 張（有效 22 張）"
---

# Beclomethasone Dipropionate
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

## Beclomethasone Dipropionate：合成糖皮質素類藥物 → 異位性皮膚炎 (atopic eczema)
{: .text-alpha }

## 一句話總結

Beclomethasone Dipropionate 是一種合成糖皮質素（皮質類固醇），在香港以鼻噴劑與吸入劑型上市。
TxGNN 模型預測它可能對**異位性皮膚炎 (atopic eczema)** 有效，
目前**沒有臨床試驗登記**，文獻有 **9 篇**，但多為間接相關的安全性、劑型或機轉研究，並非直接證明療效的對照試驗。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 異位性皮膚炎 (atopic eczema) |
| TxGNN 預測分數 | 0.9941 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 22 張／共 22 張） |
| 許可證數 | 22 張（有效 22 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Beclomethasone Dipropionate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Beclomethasone dipropionate 是一種前驅藥，會大量轉化為活性代謝物 beclomethasone-17-monopropionate。Beclomethasone dipropionate 影響鼻炎症狀的確切機轉不明。」英文原文："Beclomethasone dipropionate is a prodrug that is extensively converted to the active metabolite, beclomethasone-17-monopropionate. The precise mechanism through which beclomethasone dipropionate affects rhinitis symptoms is unknown."（[DailyMed: Qnasl (beclomethasone dipropionate) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b8d8e84-b5d2-4e56-97ec-4f72971465c5)，版本日期 2020-02-29；查閱日期 2026-11-19）。根據已知資訊，Beclomethasone Dipropionate 屬於合成糖皮質素類別，這類藥物透過活化糖皮質素受體，降低促發炎細胞激素的表現並抑制免疫細胞活化。

異位性皮膚炎是以 Th2 免疫反應為主的發炎性皮膚病，外用與全身性皮質類固醇是已確立的治療類別，因此從類別藥理來看，這個預測在生物學上說得通，也與模型給出的高分（0.9941）一致。不過這個推論建立在皮質類固醇的類別特性上，並非此藥物本身的機轉資料。

需要留意的是，有一項體外研究（PMID 8765824）指出，外用類固醇在異位性皮膚炎患者中會增強自發性 IgE 生成，這是一個可能不利的免疫訊號。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻中，雖有數篇涉及異位性皮膚炎患者使用 Beclomethasone，但多以安全性（生長、腎上腺抑制）為焦點，並非以療效為主要終點的對照試驗，也沒有隨機對照試驗。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [1476023](https://pubmed.ncbi.nlm.nih.gov/1476023/) | 1992 | 臨床研究 | Acta Derm Venereol Suppl | 口服 BDP 用於兒童難治性異位性皮膚炎，14 位中 10 位病情穩定控制（平均 1000 微克/天），但出現線性生長減緩與腎上腺功能影響的跡象 |
| [14522624](https://pubmed.ncbi.nlm.nih.gov/14522624/) | 2003 | 臨床研究 | J Dermatol Treat | 兒童使用類固醇濕敷包裹治療異位性皮膚炎，評估短期生長與骨代謝（安全性焦點） |
| [374799](https://pubmed.ncbi.nlm.nih.gov/374799/) | 1979 | 比較臨床研究 | Nihon Hifuka Gakkai Zasshi | 比較外用 BDP 與 betamethasone valerate、fluocinonide 的全身性效應（安全性焦點） |
| [8765824](https://pubmed.ncbi.nlm.nih.gov/8765824/) | 1996 | 體外機轉研究 | J Allergy Clin Immunol | 外用類固醇在異位性皮膚炎患者中增強體外自發性 IgE 生成 |
| [30911861](https://pubmed.ncbi.nlm.nih.gov/30911861/) | 2019 | 前臨床劑型研究 | AAPS PharmSciTech | BDP 微胞水凝膠於亞慢性皮膚炎動物模型的優化與評估 |
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | 回顧 | Neuroimmunomodulation | 鼻內皮質類固醇與腎上腺抑制（間接相關） |
| [11488426](https://pubmed.ncbi.nlm.nih.gov/11488426/) | 2001 | 回顧 | Jpn J Pharmacol | 過敏性疾病用藥回顧，提及吸入型 BDP（間接相關） |
| [14616123](https://pubmed.ncbi.nlm.nih.gov/14616123/) | 2003 | 回顧／臨床評論 | Allergy | 氣喘患者的皮質類固醇過敏（間接相關） |
| [7813169](https://pubmed.ncbi.nlm.nih.gov/7813169/) | 1994 | 回顧 | Clin Ter | 妊娠期過敏用藥（間接相關） |

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證，核准適應症文字在本地資料中未記錄。

<!-- review:begin hk-lic-20261117-beclomethasone_dipropionate-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有多張有效的單一成分許可證（本次資料可能僅為部分記錄），以下列出 5 張主要許可證，核准適應症文字在本地資料中未記錄。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-beclomethasone_dipropionate-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-28384 | BECONASE AQUEOUS NASAL SPRAY 0.05% | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-58338 | BELAX AQUA NASAL SPRAY 42MCG/DOSE | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-63314 | BECLOMETASONE PRESSURISED INHALATION BP 200MCG/ACTUATION (CFC FREE) | 單一成分 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 有效 |
| HK-51262 | BECLATE-50 INHALER 50MCG/ACTUATION | 單一成分 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-43841 | BECLAZONE 50 CFC-FREE INHALER | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

目前香港上市的劑型為鼻用與吸入劑型，未見外用皮膚劑型，與預測的皮膚適應症之間存在給藥途徑落差。

<!-- review:begin hk-lf-20261225-beclomethasone_dipropionate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Beclomethasone Dipropionate 在資料中有 22 項註冊，其中 22 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | beclomethasone dipropionate | 17 |
| 有效成分組合（註冊名單原文） | beclomethasone dipropionate; formoterol fumarate dihydrate | 3 |
| 有效成分組合（註冊名單原文） | beclomethasone dipropionate; formoterol fumarate | 1 |
| 有效成分組合（註冊名單原文） | beclomethasone dipropionate; formoterol fumarate; glycopyrronium (as bromide) | 1 |
| 註冊證持有商 | ZENFIELDS (H.K.) LIMITED | 5 |
| 註冊證持有商 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 4 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 3 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 3 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 2 |
| 註冊證持有商 | 其餘 5 項 | 5 |
| 製劑類別 | 單一成分 | 17 |
| 製劑類別 | 複方 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 22 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-beclomethasone_dipropionate-1 -->

## 安全性考量

- **藥物交互作用**：共查得 49 筆交互作用。重要者包括：
  - 重大（Major）：Desmopressin
  - 中度（Moderate）：Acetazolamide、Foscarnet、Furosemide、Hydrochlorothiazide、Amphotericin B（各劑型）、Bumetanide、Cisplatin 等利尿劑與具腎毒性或電解質影響的藥物
  - 輕微（Minor）：Formoterol、Salbutamol、Arformoterol
- **文獻提示的安全疑慮**：全身性吸收可能造成腎上腺抑制，兒童長期使用可能影響線性生長與骨代謝；外用類固醇亦有接觸性過敏的報告。

原廠仿單的警語與禁忌症資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接以異位性皮膚炎為對象、以療效為終點的臨床試驗或對照研究，因此證據等級僅為 L5（僅有模型預測）。現有文獻多為安全性或劑型研究，且顯示兒童全身性暴露的風險，並出現不利的 IgE 訊號。
- 香港現有劑型為鼻用與吸入劑型，與皮膚適應症的給藥途徑不符。

**若要推進需要：**
- 取得 Beclomethasone Dipropionate 的作用機轉資料與香港仿單的警語、禁忌症
- 系統性檢索直接針對異位性皮膚炎的隨機對照試驗，並與現有外用類固醇做療效與安全性比較
- 評估外用皮膚劑型的可行性與本地註冊途徑
- 針對兒童族群制定腎上腺功能與生長監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有多張有效的單一成分許可證（本次資料可能僅為部分記錄），以下列出 5 張主」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Qnasl (beclomethasone dipropionate) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b8d8e84-b5d2-4e56-97ec-4f72971465c5) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 22 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

