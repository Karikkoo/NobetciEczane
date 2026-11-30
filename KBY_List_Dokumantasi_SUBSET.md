# KBY SharePoint - Liste ve Alan Dokümanu (Daraltılmış)

Site: `http://pys.softtech/kby`
Tarih: 2026-11-30 22:04
Liste sayısı: 26

Tam dokümanın alt kümesi. İçindekiler / formüller / choice seçenekleri / lookup hedefleri aynen korunur.

## İçindekiler

1. [Açık Konular](#liste-1)
2. [Aksiyon Takip](#liste-2)
3. [Bağımlılıklar](#liste-3)
4. [Bölümler](#liste-4)
5. [CR Listesi](#liste-5)
6. [Direktörlükler/Birimler](#liste-6)
7. [Facilitator Listesi](#liste-7)
8. [İş İzin Eğitim Günleri](#liste-8)
9. [Kazanımlar](#liste-9)
10. [Kesit Karşılaştırma](#liste-10)
11. [Kişi Listesi](#liste-11)
12. [KMB Talepleri](#liste-12)
13. [KMK Gündem](#liste-13)
14. [Mimari Gündem](#liste-14)
15. [MP Bütçe](#liste-15)
16. [Müdürlükler](#liste-16)
17. [Portföy Kritik Konular](#liste-17)
18. [Proje Statü](#liste-18)
19. [Projeler](#liste-19)
20. [Protokol Listesi](#liste-20)
21. [Riskler](#liste-21)
22. [Sunum-Şablon](#liste-22)
23. [Takım Listesi](#liste-23)
24. [Talep Planlanan Efor](#liste-24)
25. [Teslimatlar](#liste-25)
26. [Uygulama Portföyü](#liste-26)

---

<a id="liste-1"></a>
## 1. Açık Konular

- **Entity type:** IssueListList
- **GUID:** 8671d56c-72f6-4afa-bc37-cde6a61cd0fa
- **URL:** http://pys.softtech/kby/Lists/IssueList
- **Kayıt sayısı:** 505
- **Alan sayısı:** 82

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `A_x00e7__x0131_k_x0020_Konu_x002` | Açık Konu_x002 | Açık Konu Kaynağı | Choice | Evet | mode=Dropdown Seçenekler: Proje; Teslimat; Genel; Talep |
| 2 | `Takip_x0020_Seviyesi` | Takip Seviyesi | Takip Seviyesi | Choice | Hayır | mode=Dropdown Seçenekler: Proje Yöneticisi; Direktör; Üst Yönetim |
| 3 | `Title` | Title | Açık Konu Kısa Adı | Text | Evet | max=150 |
| 4 | `A_x00e7__x0131_klama` | Açıklama | Açıklama | Note | Evet |  |
| 5 | `Sorumlu_x0020_Ki_x015f_i` | Sorumlu Kişi | Sorumlu Kişi | Text | Evet | max=255 |
| 6 | `Talep_x0020_No` | Talep No | Talep No | Text | Hayır |  |
| 7 | `Proje_x0020_Kodu` | Proje Kodu | Proje Kodu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 8 | `Teslimat_x0020_No` | Teslimat No | Teslimat No | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=LinkTitleNoMenu |
| 9 | `Ana_x0020_Sorumlu_x0020_Direkt_x` | Ana Sorumlu Direkt_x | Açık Konu Sahibi Direktörlük | Lookup | Evet | hedef liste=Direktörlükler/Birimler, gösterilen alan=Title |
| 10 | `_x0130_lgili_x0020_Risk_x0028_le` | İlgili Risk(le | İlgili Risk ID(leri) | LookupMulti | Hayır | hedef liste=Riskler, gösterilen alan=ID |
| 11 | `_x0130_leten_x0020_Ki_x015f_i` | İleten Kişi | İleten Kişi | Text | Hayır | max=255 |
| 12 | `Hedef_x0020_Tarih` | Hedef Tarih | Hedef Tarih | DateTime | Hayır | format=DateOnly |
| 13 | `Efor_x0020__x0028_adam_x002e_g_x` | Efor (adam.g_x | Efor (adam.gün) | Number | Hayır |  |
| 14 | `_x00d6_nem_x0020_Derecesi` | Önem Derecesi | Önem Derecesi | Choice | Evet | mode=Dropdown Seçenekler: 1-Düşük; 2-Orta; 3-Yüksek |
| 15 | `Durum` | Durum | Durum | Choice | Evet | mode=Dropdown Seçenekler: Açık; Kapalı; Askıda; İptal; Karar Bekliyor |
| 16 | `_x00c7__x00f6_z_x00fc_m_x0020__x` | Çözüm _x | Güncel Durum Açıklama | Note | Hayır |  |
| 17 | `NewColumn1` | NewColumn1 | Garden’a Taşınacak mı? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 18 | `Kapan_x0131__x015f__x0020_Tarihi` | Kapanış Tarihi | Kapanış Tarihi | DateTime | Hayır | format=DateOnly |
| 19 | `Garden_x2019_a_x0020_Geli_x015f_` | Garden’a Geliş | Garden’a Geliş Tarihi | DateTime | Hayır | format=DateOnly |
| 20 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 21 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 22 | `LinkTitleNoMenu` | LinkTitleNoMenu | Açık Konu Kısa Adı | Computed | Hayır |  |
| 23 | `LinkTitle` | LinkTitle | Açık Konu Kısa Adı | Computed | Hayır |  |
| 24 | `LinkTitle2` | LinkTitle2 | Açık Konu Kısa Adı | Computed | Hayır | Gizli |
| 25 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 26 | `Proje_x0020_Kodu_x003a_Proje_x00` | Proje Kodu:Proje_x00 | Proje Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 27 | `Teslimat_x0020_No_x003a_Teslimat` | Teslimat No:Teslimat | Teslimat Adı | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Adı |
| 28 | `_x0130_lgili_x0020_Risk_x0028_le0` | İlgili Risk(le0 | İlgili Risk Kısa Ad(lar)ı | LookupMulti | Hayır | hedef liste=Riskler, gösterilen alan=LinkTitleNoMenu |
| 29 | `Ba_x011f__x0131_ml_x0131_l_x0131` | Bağımlıl_x0131 | Bağımlılık Açıklama | Note | Hayır |  |
| 30 | `Garden_x0020_Tipi` | Garden Tipi | Garden Tipi | Choice | Hayır | mode=Dropdown Seçenekler: Banka Garden; Softtech Garden |
| 31 | `ID` | ID | ID | Counter | Hayır |  |
| 32 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 33 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 34 | `Created` | Created | Created | DateTime | Hayır |  |
| 35 | `Author` | Author | Created By | User | Hayır |  |
| 36 | `Editor` | Editor | Modified By | User | Hayır |  |
| 37 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 38 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 39 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 40 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 41 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 42 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 43 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 44 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 45 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 46 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 47 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 48 | `Order` | Order | Order | Number | Hayır | Gizli |
| 49 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 50 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 51 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 52 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 53 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 54 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 55 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 56 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 57 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 58 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 59 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 60 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 61 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 62 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 63 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 64 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 65 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 66 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 67 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 68 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 69 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 70 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 71 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 72 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 73 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 74 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 75 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 76 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 77 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 78 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 79 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 80 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 81 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 82 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Açık Konu Kaynağı` (Choice, Dropdown):
  - Proje
  - Teslimat
  - Genel
  - Talep
- `Takip Seviyesi` (Choice, Dropdown):
  - Proje Yöneticisi
  - Direktör
  - Üst Yönetim
- `Önem Derecesi` (Choice, Dropdown):
  - 1-Düşük
  - 2-Orta
  - 3-Yüksek
- `Durum` (Choice, Dropdown):
  - Açık
  - Kapalı
  - Askıda
  - İptal
  - Karar Bekliyor
- `Garden’a Taşınacak mı?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Garden Tipi` (Choice, Dropdown):
  - Banka Garden
  - Softtech Garden

---

<a id="liste-2"></a>
## 2. Aksiyon Takip

- **Entity type:** Aksiyon_x0020_TakipList
- **GUID:** 72976955-dc86-45e2-b2f6-9788106318b5
- **URL:** http://pys.softtech/kby/Lists/Aksiyon Takip
- **Kayıt sayısı:** 596
- **Alan sayısı:** 77

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Title` | Title | Aksiyon | Text | Evet | max=255 |
| 2 | `Aksiyon_x0020_A_x00e7__x0131_kla` | Aksiyon Açıkla | Aksiyon Açıklaması | Note | Evet |  |
| 3 | `_x0130_li_x015f_kili_x0020_Proje` | İlişkili Proje | İlişkili Proje | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Aktif Proje |
| 4 | `_x0130_li_x015f_kili_x0020_Tesli` | İlişkili Tesli | İlişkili Teslimat | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Aktif Teslimat |
| 5 | `Aksiyon_x0020_Bekleyen_x0020_Dir` | Aksiyon Bekleyen Dir | Aksiyon Bekleyen Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Aktif Direktörl_x00f |
| 6 | `Aksiyon_x0020_Bekleyen_x0020_Ki_` | Aksiyon Bekleyen Ki_ | Aksiyon Bekleyen Kişi | Lookup | Evet | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 7 | `Aksiyon_x0020_Kategorisi_x002f_N` | Aksiyon Kategorisi/N | Aksiyon Kategorisi/Nedeni | Choice | Evet | mode=Dropdown Seçenekler: Hatırlatma; Bilgi Toplama; Genel Müdür Sufle; BT Talebi; Yasal Konu; Plateau Versiyon Geçişi; Bulgu; Üst Yönetim Talebi; Portföy Gündemi; BT Yönetişim; Protokol Takip; Garden Takip; Diğer |
| 8 | `Beklenen_x0020_Aksiyon_x0020_Tar` | Beklenen Aksiyon Tar | Beklenen Aksiyon Tarihi | DateTime | Evet | format=DateOnly |
| 9 | `Hat_x0131_rlatmaya_x0020_Ba_x015` | Hatırlatmaya Ba_x015 | Hatırlatmaya Başlama Tarihi | DateTime | Evet | format=DateOnly |
| 10 | `Hat_x0131_rlatma_x0020_Periyodu` | Hatırlatma Periyodu | Hatırlatma Periyodu | Choice | Hayır | mode=RadioButtons Seçenekler: Günlük; Aksiyon tarihinden 3 gün öncesi; Aksiyon tarihinden 2 gün öncesi; Aksiyon tarihinden 1 gün öncesi; Sadece aksiyon tarihinde |
| 11 | `Aksiyon_x0020_Beklenen_x0020_Dir` | Aksiyon Beklenen Dir | Aksiyon Beklenen Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Aktif Direktörl_x00f |
| 12 | `Aksiyon_x0020_Beklenen_x0020_M_x` | Aksiyon Beklenen M_x | Aksiyon Beklenen Müdürlük | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Aktif Müdürl_x |
| 13 | `Aksiyon_x0020_Beklenen_x0020_Sor` | Aksiyon Beklenen Sor | Aksiyon Beklenen Sorumlu | Lookup | Hayır | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 14 | `Aksiyon_x0020_Beklenen_x0020_Tak` | Aksiyon Beklenen Tak | Aksiyon Beklenen Takım/Kişi E-Postaları | Text | Hayır | max=255 |
| 15 | `CC_x0027_ye_x0020_Eklenecek_x002` | CC'ye Eklenecek_x002 | CC'ye Eklenecek E-Postalar | Text | Hayır | max=255 |
| 16 | `Aksiyon_x0020_Durumu` | Aksiyon Durumu | Aksiyon Durumu | Choice | Evet | mode=Dropdown Seçenekler: Başlamadı; Devam Ediyor; Tamamlandı; İptal |
| 17 | `Aksiyon_x0020_G_x00fc_ncel_x0020` | Aksiyon Güncel_x0020 | Aksiyon Güncel Durum | Note | Hayır |  |
| 18 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 19 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 20 | `LinkTitleNoMenu` | LinkTitleNoMenu | Aksiyon | Computed | Hayır |  |
| 21 | `LinkTitle` | LinkTitle | Aksiyon | Computed | Hayır |  |
| 22 | `LinkTitle2` | LinkTitle2 | Aksiyon | Computed | Hayır | Gizli |
| 23 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 24 | `Aksiyon_x0020_G_x00fc_ncel_x00200` | Aksiyon Güncel_x00200 | Aksiyon Güncel Durum Dolu mu? | Boolean | Hayır |  |
| 25 | `WFAksiyo` | WFAksiyo | WF_AksiyonTakip | WorkflowStatus | Hayır |  |
| 26 | `ID` | ID | ID | Counter | Hayır |  |
| 27 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 28 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 29 | `Created` | Created | Created | DateTime | Hayır |  |
| 30 | `Author` | Author | Created By | User | Hayır |  |
| 31 | `Editor` | Editor | Modified By | User | Hayır |  |
| 32 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 33 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 34 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 35 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 36 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 37 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 38 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 39 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 40 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 41 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 42 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 43 | `Order` | Order | Order | Number | Hayır | Gizli |
| 44 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 45 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 46 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 47 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 48 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 49 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 50 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 51 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 52 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 53 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 54 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 55 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 56 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 57 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 58 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 59 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 60 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 61 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 62 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 63 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 64 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 65 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 66 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 67 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 68 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 69 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 70 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 71 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 72 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 73 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 74 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 75 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 76 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 77 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Aksiyon Kategorisi/Nedeni` (Choice, Dropdown):
  - Hatırlatma
  - Bilgi Toplama
  - Genel Müdür Sufle
  - BT Talebi
  - Yasal Konu
  - Plateau Versiyon Geçişi
  - Bulgu
  - Üst Yönetim Talebi
  - Portföy Gündemi
  - BT Yönetişim
  - Protokol Takip
  - Garden Takip
  - Diğer
- `Hatırlatma Periyodu` (Choice, RadioButtons):
  - Günlük
  - Aksiyon tarihinden 3 gün öncesi
  - Aksiyon tarihinden 2 gün öncesi
  - Aksiyon tarihinden 1 gün öncesi
  - Sadece aksiyon tarihinde
- `Aksiyon Durumu` (Choice, Dropdown):
  - Başlamadı
  - Devam Ediyor
  - Tamamlandı
  - İptal

---

<a id="liste-3"></a>
## 3. Bağımlılıklar

- **Entity type:** BagimliliklarList
- **GUID:** 6f5d5d94-cd81-42bb-ad4e-9c034896200c
- **URL:** http://pys.softtech/kby/Lists/Bagimliliklar
- **Kayıt sayısı:** 2412
- **Alan sayısı:** 94

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Durum` | Durum | Durum | Choice | Evet | mode=Dropdown Seçenekler: Açık; Kapalı |
| 2 | `Title` | Title | Bağımlılık Kısa Ad | Text | Evet | max=150 |
| 3 | `A_x00e7__x0131_klama` | Açıklama | Açıklama | Note | Evet |  |
| 4 | `Teslimat_x0020_No` | Teslimat No | Teslimat No | Lookup | Evet | hedef liste=Teslimatlar, gösterilen alan=Title |
| 5 | `Tipi` | Tipi | Tipi | Choice | Hayır | mode=Dropdown Seçenekler: Kaynak Uzmanlığı; Kaynak Sayısı; Diğer Domain Kaynak; Dış Kaynak; Teknik-Altyapı; Teknik-Test; Teknik-Sürüm; Firma; Lisans ve Sertifikasyon; Teslimat Sıra İlişkisi; Teslimat Tarih Bağımlılığı; Veri ve Sistemsel Dönüşüm Bağımlılığı |
| 6 | `Ba_x011f__x0131_ml_x0131__x0020_4` | Bağımlı 4 | Bağımlı Olduğu Müdürlük (Yeni) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Aktik Müdürl_x |
| 7 | `_x0130_lgili_x0020_Teslimat_x002` | İlgili Teslimat_x002 | Bağımlı Olduğu Teslimat(lar) | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=LinkTitleNoMenu |
| 8 | `Hedef_x0020_Tarih` | Hedef Tarih | Hedef Tarih | DateTime | Evet | format=DateOnly |
| 9 | `Ger_x00e7_ekle_x015f_en` | Gerçekleşen | Gerçekleşen | DateTime | Hayır | format=DateOnly |
| 10 | `Ba_x011f__x0131_ml_x0131__x0020_3` | Bağımlı 3 | Bağımlı Olduğu Müdürlük | Lookup | Hayır | hedef liste=Müdürlükler-2018, gösterilen alan=LinkTitleNoMenu |
| 11 | `_x0130_lgili_x0020_Proje_x0028_l` | İlgili Proje(l | Bağımlı Olduğu Proje(ler) | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 12 | `Proje_x0020_Kodu_x0020__x0028_W_` | Proje Kodu (W_ | Proje Kodu (W) | Text | Hayır | max=100 |
| 13 | `Teslimat_x0020_No_x002b_Teslimat` | Teslimat No+Teslimat | Teslimat No+Teslimat Adı | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=TN |
| 14 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 15 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 16 | `LinkTitleNoMenu` | LinkTitleNoMenu | Bağımlılık Kısa Ad | Computed | Hayır |  |
| 17 | `LinkTitle` | LinkTitle | Bağımlılık Kısa Ad | Computed | Hayır |  |
| 18 | `LinkTitle2` | LinkTitle2 | Bağımlılık Kısa Ad | Computed | Hayır | Gizli |
| 19 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 20 | `Ba_x011f__x0131_ml_x0131__x0020_` | Bağımlı  | Bağımlı Olduğu Teslimat Ad(lar)ı | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Adı |
| 21 | `Ba_x011f__x0131_ml_x0131__x0020_0` | Bağımlı 0 | Bağımlı Olduğu Proje Ad(lar)ı | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 22 | `Bagimlil` | Bagimlil | Bagimliliklar_Workflow | WorkflowStatus | Hayır |  |
| 23 | `Ba_x011f__x0131_ml_x0131__x0020_2` | Bağımlı 2 | Proje Yöneticisi (L) | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 24 | `Teslimat_x0020_No_x003a_Teslimat0` | Teslimat No:Teslimat0 | Teslimat: Ana Sorumlu Direktörlük | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Ana Sorumlu |
| 25 | `Teslimat_x0020_No_x003a_Teslimat1` | Teslimat No:Teslimat1 | Teslimat No:Teslimat | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Title |
| 26 | `Teslimat_x0020_No_x003a_A_x015f_` | Teslimat No:Aş | Teslimat No:Aşaması (C) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Aşaması _x0028 |
| 27 | `Teslimat_x0020_No_x003a_Yay_x002` | Teslimat No:Yay_x002 | Teslimat No:Yay. Bitiş (BL) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Yaygınlaştırma |
| 28 | `Ba_x011f__x0131_ml_x0131__x0020_1` | Bağımlı 1 | Bağımlı Olduğu Proje(ler):YHL(WT) | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=YHL(WT) |
| 29 | `Ba_x011f__x0131_ml_x0131__x0020_5` | Bağımlı 5 | Bağımlı Olduğu Müdürlük (Yeni):Bağlı Olduğu Direktörlük (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Bağlı Oldu_x014 |
| 30 | `Teslimat_x0020_No_x003a_Teslimat` | Teslimat No:Teslimat | Teslimat No:Teslimat 2020 Banka MP Dahil Mi | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat 2017 MP_x00 |
| 31 | `Teslimat_x0020_No_x003a_2020_x00` | Teslimat No:2020_x00 | Teslimat No:2020 Tüm MP dahil mi? | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=2019 Tüm_x0020 |
| 32 | `Teslimat_x0020_No_x003a__x0130_l` | Teslimat No:İl | Teslimat No:İlişkili Talep (WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=İlişkili Talep0 |
| 33 | `Teslimat_x0020_No_x003a_YHL_x002` | Teslimat No:YHL_x002 | Teslimat No:YHL(WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=YHL(WT) |
| 34 | `Teslimat_x0020_No_x003a_PY_x0028` | Teslimat No:PY_x0028 | Teslimat No:PY(WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=PY(WT) |
| 35 | `Teslimat_x0020_No_x003a_Proje_x0` | Teslimat No:Proje_x0 | Teslimat No:Proje Kodu (WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Proje Kodu (WT |
| 36 | `Ba_x011f__x0131_ml_x0131__x0020_6` | Bağımlı 6 | Bağımlı Olduğu Direktör: EPosta | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Kod |
| 37 | `Ba_x011f__x0131_ml_x0131__x0020_7` | Bağımlı 7 | Bağımlı Olduğu Direktör: EPosta:Direktör e-posta (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Direktör e-pos |
| 38 | `Ba_x011f__x0131_ml_x0131__x0020_8` | Bağımlı 8 | Bağımlı Olduğu Müdürlük (Yeni):Direktör e-posta (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Direktör e-pos |
| 39 | `Ba_x011f__x0131_ml_x0131__x0020_9` | Bağımlı 9 | Bağımlı Olduğu Müdürlük (Yeni):Direktörlük Yetkinlik Hat ePosta (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Direktörlük Ye |
| 40 | `Ba_x011f__x0131_ml_x0131__x0020_10` | Bağımlı 10 | Bağımlı Olduğu Müdürlük (Yeni):Müdürlük/Takım(WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Title |
| 41 | `Ba_x011f__x0131_ml_x0131__x0020_11` | Bağımlı 11 | Bağımlı Olduğu Müdürlük (Yeni):Bağlı Olduğu Direktörlük:Facilitatorler ePosta (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Bağlı Oldu_x017 |
| 42 | `Ba_x011f__x0131_ml_x0131__x0020_12` | Bağımlı 12 | Bağımlı Olduğu Teslimat(lar):Teslimat Ana Sorumlu Direktörlük (WT) | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Ana Sorumlu |
| 43 | `ID` | ID | ID | Counter | Hayır |  |
| 44 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 45 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 46 | `Created` | Created | Created | DateTime | Hayır |  |
| 47 | `Author` | Author | Created By | User | Hayır |  |
| 48 | `Editor` | Editor | Modified By | User | Hayır |  |
| 49 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 50 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 51 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 52 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 53 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 54 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 55 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 56 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 57 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 58 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 59 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 60 | `Order` | Order | Order | Number | Hayır | Gizli |
| 61 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 62 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 63 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 64 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 65 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 66 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 67 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 68 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 69 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 70 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 71 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 72 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 73 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 74 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 75 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 76 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 77 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 78 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 79 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 80 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 81 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 82 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 83 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 84 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 85 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 86 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 87 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 88 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 89 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 90 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 91 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 92 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 93 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 94 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Durum` (Choice, Dropdown):
  - Açık
  - Kapalı
- `Tipi` (Choice, Dropdown):
  - Kaynak Uzmanlığı
  - Kaynak Sayısı
  - Diğer Domain Kaynak
  - Dış Kaynak
  - Teknik-Altyapı
  - Teknik-Test
  - Teknik-Sürüm
  - Firma
  - Lisans ve Sertifikasyon
  - Teslimat Sıra İlişkisi
  - Teslimat Tarih Bağımlılığı
  - Veri ve Sistemsel Dönüşüm Bağımlılığı

---

<a id="liste-4"></a>
## 4. Bölümler

- **Entity type:** BlmlerList
- **GUID:** 82f234d8-1dcf-44b8-9910-075d9ac27294
- **URL:** http://pys.softtech/kby/Lists/Blmler
- **Kayıt sayısı:** 73
- **Alan sayısı:** 63

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 2 | `Title` | Title | Bölüm Adı | Text | Evet | max=255 |
| 3 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 4 | `LinkTitleNoMenu` | LinkTitleNoMenu | Bölüm Adı | Computed | Hayır |  |
| 5 | `LinkTitle` | LinkTitle | Bölüm Adı | Computed | Hayır |  |
| 6 | `LinkTitle2` | LinkTitle2 | Bölüm Adı | Computed | Hayır | Gizli |
| 7 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 8 | `B_x00f6_l_x00fc_m_x0020_M_x00fc_` | Bölüm Mü | Bölüm Müdürü | Text | Hayır | max=255 |
| 9 | `WFDirekt` | WFDirekt | WF_Bolumler_N | WorkflowStatus | Hayır |  |
| 10 | `B_x00f6_l_x00fc_m_x0020_K_x0131_` | Bölüm Kı | Bölüm Kısaltması | Text | Hayır | max=255 |
| 11 | `Durum` | Durum | Durum | Choice | Hayır | mode=Dropdown Seçenekler: Güncel; Eski |
| 12 | `ID` | ID | ID | Counter | Hayır |  |
| 13 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 14 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 15 | `Created` | Created | Created | DateTime | Hayır |  |
| 16 | `Author` | Author | Created By | User | Hayır |  |
| 17 | `Editor` | Editor | Modified By | User | Hayır |  |
| 18 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 19 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 20 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 21 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 22 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 23 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 24 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 25 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 26 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 27 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 28 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 29 | `Order` | Order | Order | Number | Hayır | Gizli |
| 30 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 31 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 32 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 33 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 34 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 35 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 36 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 37 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 38 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 39 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 40 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 41 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 42 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 43 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 44 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 45 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 46 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 47 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 48 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 49 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 50 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 51 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 52 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 53 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 54 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 55 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 56 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 57 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 58 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 59 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 60 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 61 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 62 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 63 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Durum` (Choice, Dropdown):
  - Güncel
  - Eski

---

<a id="liste-5"></a>
## 5. CR Listesi

- **Entity type:** CRListesiList
- **GUID:** 388005e0-ceee-4d34-bf52-a5e1b50c6922
- **URL:** http://pys.softtech/kby/Lists/CRListesi
- **Kayıt sayısı:** 2193
- **Alan sayısı:** 122

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Ait_x0020_Oldu_x011f_u_x0020_De_0` | Ait Olduğu De_0 | Protokol | Lookup | Evet | hedef liste=Protokol Listesi, gösterilen alan=LinkTitleNoMenu |
| 2 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x` | Yürürlükteki_x | Değişecek Olan Protokol | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=LinkTitleNoMenu |
| 3 | `Proje_x0020_Kodu0` | Proje Kodu0 | Proje Kodu | Lookup | Evet | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 4 | `Teslimat_x0020_Bilgisi` | Teslimat Bilgisi | Teslimat Bilgisi | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=LinkTitleNoMenu |
| 5 | `Title` | Title | Değişiklik No | Text | Evet | max=255 |
| 6 | `CR_x0020_Ad_x0131_` | CR Adı | Değişiklik Adı | Text | Evet | max=255 |
| 7 | `Talebin_x0020_Geldi_x011f_i_x002` | Talebin Geldiği_x002 | Kanal | Choice | Evet | mode=RadioButtons Seçenekler: Jira/Maximo; Toplantı Notu; E-posta |
| 8 | `_x0130_lgili_x0020_Talep` | İlgili Talep | İlgili Belgeler | Text | Hayır | max=255 |
| 9 | `Analiz_x0020_Sorumlusu0` | Analiz Sorumlusu0 | Analiz Sorumlusu | User | Evet |  |
| 10 | `Talebi_x0020_Yapan_x0020_Ki_x015` | Talebi Yapan Ki_x015 | CR İleten Kişi | Text | Evet | max=255 |
| 11 | `Talep_x0020_Tarihi` | Talep Tarihi | Değişiklik Tarihi | DateTime | Evet | format=DateOnly |
| 12 | `Talep_x0020_Detay_x0020_A_x00e7_` | Talep Detay Aç | Değişiklik Gerekçesi | Note | Evet |  |
| 13 | `Alternatif_x0020__x002f__x0020__` | Alternatif / _ | Alternatif / Öneriler | Note | Hayır |  |
| 14 | `_x00d6_nemi` | Önemi | Önemi | Choice | Evet | mode=Dropdown Seçenekler: Düşük; Orta; Yüksek |
| 15 | `Reddedilme_x0020_Nedeni` | Reddedilme Nedeni | Reddedilme Nedeni | Choice | Evet | mode=Dropdown Seçenekler: Yok; Teknik Uygunsuzluk; Kapsam Dışı CR |
| 16 | `Etki_x0020_analizi_x0020_a_x00e7` | Etki analizi a_x00e7 | Etki analizi açıklama | Note | Hayır |  |
| 17 | `Talebin_x0020__x0130_letildi_x01` | Talebin İletildi_x01 | Değ. Gerçekleştiği Aşama | Choice | Evet | mode=Dropdown Seçenekler: Kapsam Belirleme; Planlama; Analiz; Tasarım; Yazılım; Uygulama Test; Kullanıcı Kabul Testi; Pilot |
| 18 | `De_x011f_i_x015f_iklik_x0020_Seb0` | Değişiklik Seb0 | Değişiklik Sebebi | MultiChoice | Evet | mode=Multi Seçenekler: Kapsam belirleme sonrası revizyon; Gereksinimin net olmaması; İş birimi yeni gereksinim; İş birimi karar değişikliği; Yeni yasal gerekçeye / mevzuata uyum; Bağımlı projelerdeki gecikmeler; Dış Firma kaynaklı faktörler; Proje önceliklerinin değişmesi; Proje planlamasının eksik yapılması; Kaynak Kısıtları; Bütçe revizyonu; Teknik kısıt; Teknik çözümde karar değişikliği; Yeni servis geçişi zorunluluğu; Test sürecinde yazılım kalitesinden kaynaklı uzamalar; Altyapı kapasite gereksinimleri karşılanamaması |
| 19 | `De_x011f_i_x015f_iklik_x0020_Boy` | Değişiklik Boy | Değişiklik Boyutu | Choice | Evet | mode=Dropdown Seçenekler: Kapsam Belirleme Sonrası Revizyon; Minör; Majör |
| 20 | `Kestirilen_x0020_Maliyet_x0020__2` | Kestirilen Maliyet _2 | Kest. Maliyet - Kapsam Belirleme | Number | Evet |  |
| 21 | `Kestirilen_x0020_Maliyet_x0020__` | Kestirilen Maliyet _ | Kest. Maliyet - Proje Yönetimi | Number | Evet |  |
| 22 | `Kestirilen_x0020_Analiz_x0020_Ma` | Kestirilen Analiz Ma | Kest. Maliyet - Analiz | Number | Evet |  |
| 23 | `Kestirilen_x0020_Yaz_x0131_l_x01` | Kestirilen Yazıl_x01 | Kest. Maliyet - Teknik | Number | Evet |  |
| 24 | `Kestirilen_x0020_Test_x0020_Mali` | Kestirilen Test Mali | Kest. Maliyet - Test | Number | Evet |  |
| 25 | `Kestirilen_x0020_Maliyet_x0020__0` | Kestirilen Maliyet _0 | Kest. - Kalite-Konfig. | Number | Evet |  |
| 26 | `Kestirilen_x0020_Maliyet_x0020__1` | Kestirilen Maliyet _1 | Kest. Maliyet - Diğer | Number | Evet |  |
| 27 | `Kest_x002e__x0020_Maliyet_x0020_0` | Kest. Maliyet 0 | Kest. Maliyet - Product Owner | Number | Evet |  |
| 28 | `Kest_x002e__x0020_Maliyet_x0020_` | Kest. Maliyet  | Kest. Maliyet - Scrum Master | Number | Evet |  |
| 29 | `Kest_x002e__x0020_Maliyet_x0020_1` | Kest. Maliyet 1 | Kest. Maliyet - Geliştirme Takımı (Analist-Geliştirici) | Number | Evet |  |
| 30 | `Kest_x002e__x0020_Maliyet_x0020_2` | Kest. Maliyet 2 | Kest. Maliyet - Geliştirme Takımı (Test) | Number | Evet |  |
| 31 | `Kestirilen_x0020_Toplam_x0020_Ma` | Kestirilen Toplam Ma | Değişiklik Maliyeti (Eski) | Calculated | Hayır | formula==Kestirilen Analiz Ma+Kestirilen Maliyet _1+Kestirilen Maliyet _0+Kestirilen Maliyet _2+Kestirilen Maliyet _+Kestirilen Yazıl_x01+Kestirilen Test Mali+Kest. Maliyet 0+Kest. Maliyet +Kest. Maliyet 1+Kest. Maliyet 2 (sonuç: Number) |
| 32 | `Min_x00f6_r_x0020_CR_x0020_S_x01` | Minör CR S_x01 | Minör CR Sınırı | Number | Hayır |  |
| 33 | `Min_x00f6_r_x0020_Kontrol` | Minör Kontrol | Minör/Majör Kontrol | Calculated | Hayır | formula==IF(Değişiklik Boy="Kapsam Belirleme Sonrası Revizyon","KBSR",IF(Minör CR S_x01="","--",IF(Değişiklik Boy="Majör","Majör",IF(Kestirilen Toplam Ma>Minör CR S_x01,"Majör Olmalı","Minör")))) (sonuç: Text) |
| 34 | `_x0031__x002d_De_x011f_i_x015f_i` | 1-Değişi | 1-Değişiklik talebi baseline alınmış gereksinimlerle çelişiyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 35 | `_x0032__x002d__x0130_letilen_x00` | 2-İletilen_x00 | 2-İletilen değişiklik talebi ile ilişkili gereksinimler var mı? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 36 | `_x0033__x002d_De_x011f_i_x015f_i` | 3-Değişi | 3-Değişiklik talebi gerçekleştirilmemesi diğer gereksinimler üzerinde etki yaratıyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 37 | `_x0034__x002d_De_x011f_i_x015f_i` | 4-Değişi | 4-Değişiklik talebi gerçekleştirmenin riskleri var mı? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 38 | `_x0035__x002d_De_x011f_i_x015f_i` | 5-Değişi | 5-Değişiklik talebinin gerçekleştirilmesi diğer gereksinimler üzerinde etki yaratıyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 39 | `_x0036__x002d_De_x011f_i_x015f_i` | 6-Değişi | 6-Değişiklik talebi, performans gereksinimlerini ya da diğer kalite parametrelerini etkiliyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 40 | `_x0037__x002d_De_x011f_i_x015f_i` | 7-Değişi | 7-Değişiklik talebi, sistem bileşenlerinin güvenliği ve güvenilirliği üzerinde kritik etkilere sebep olacak değişiklikleri tetikliyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 41 | `_x0038__x002d_De_x011f_i_x015f_i` | 8-Değişi | 8-Değişiklik talebi, teknik kısıtlar ve geliştiricilerin yeterlilik düzeyi açısından uygulanabilir mi? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 42 | `_x0039__x002d_De_x011f_i_x015f_i` | 9-Değişi | 9-Değişiklik talebi, geliştirme, test ve entegrasyon ortamları açısından uygun mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 43 | `_x0031_0_x002d_De_x011f_i_x015f_` | 10-Değiş | 10-Değişikliklerin uygulanması ve test edilmesi için araç ihtiyacı var mı? Varsa tanımlanmış mı? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 44 | `_x0031_1_x002d_De_x011f_i_x015f_` | 11-Değiş | 11-Değişiklik talebi, güncel proje planı üzerindeki bağımlılıklar, efor  ve maliyetlerde değişikliğe sebep oluyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 45 | `_x0031_2_x002d_De_x011f_i_x015f_` | 12-Değiş | 12-Değişiklik talebinin doğrulanması için prototipleme ya da diğer kullanıcı girdilerinin sağlanması gerekiyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 46 | `_x0031_3_x002d_De_x011f_i_x015f_` | 13-Değiş | 13-Değişiklik talebinin kabulü durumunda projede şu ana kadar gerçekleştirilen efor da kayıp olacak mı? Olacaksa ne kadar? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 47 | `_x0031_4_x002d_De_x011f_i_x015f_` | 14-Değiş | 14-Değişiklik talebi, ürünün birim maliyetlerinde artışa sebep olacak mı? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 48 | `_x0031_5_x002d_De_x011f_i_x015f_` | 15-Değiş | 15-Değişiklik talebi; proje, kalite veya eğitim planlarında değişikliğe sebep oluyor mu? | Choice | Evet | mode=RadioButtons Seçenekler: Minör CR / Kapsam Belirleme Sonrası Revizyon |
| 49 | `Etki_x0020_Kontrol` | Etki Kontrol | Etki Toplam | Calculated | Hayır | formula==IF(Değişiklik Boy="Minör","Minör",1-Değişi&2-İletilen_x00&3-Değişi&4-Değişi&5-Değişi&6-Değişi&7-Değişi&8-Değişi&9-Değişi&10-Değiş&11-Değiş&12-Değiş&13-Değiş&14-Değiş&15-Değiş) (sonuç: Text) |
| 50 | `Etki_x0020_Kontrol0` | Etki Kontrol0 | Etki Kontrol | Calculated | Hayır | formula==IF(LEN(Etki Kontrol)<60,"Hata",IF(ISNUMBER(FIND("Minör CR",Etki Kontrol)),"Hata","OK")) (sonuç: Text) |
| 51 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 52 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 53 | `LinkTitleNoMenu` | LinkTitleNoMenu | Değişiklik No | Computed | Hayır |  |
| 54 | `LinkTitle` | LinkTitle | Değişiklik No | Computed | Hayır |  |
| 55 | `LinkTitle2` | LinkTitle2 | Değişiklik No | Computed | Hayır | Gizli |
| 56 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 57 | `CRIDKont` | CRIDKont | CR ID Kontrol | WorkflowStatus | Hayır |  |
| 58 | `Teslimat_x0020_Bilgisi_x003a_Tes` | Teslimat Bilgisi:Tes | Teslimat Adı | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Adı |
| 59 | `Proje_x0020_Kodu_x003a_Proje_x00` | Proje Kodu:Proje_x00 | Proje Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 60 | `Proje_x0020_Kodu_x003a_Proje_x000` | Proje Kodu:Proje_x000 | Proje Yöneticisi | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 61 | `Proje_x0020_Kodu_x003a_M_x00fc__` | Proje Kodu:Mü_ | Müşteri | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Müşteri |
| 62 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x0` | Yürürlükteki_x0 | Protokol Minör CR Sınırı | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Minör CR S_x01 |
| 63 | `De_x011f_i_x015f_ecek_x0020_Olan` | Değişecek Olan | Değişecek Olan Protokol Tipi | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Tip (C) |
| 64 | `De_x011f_i_x015f_iklik_x0020_Seb` | Değişiklik Seb | Değişiklik Sebebi(Eski) | MultiChoice | Hayır | mode=Multi Seçenekler: Kapsam belirleme sonrası revizyon; Gereksinimin net olmaması; İş birimi yeni gereksinim; İş birimi karar değişikliği; Yeni yasal gerekçeye / mevzuata uyum; Bağımlı projelerdeki gecikmeler; Dış Firma kaynaklı faktörler; Proje önceliklerinin değişmesi; Proje planlamasının eksik yapılması; Kaynak Kısıtları; Bütçe revizyonu; Teknik kısıt; Teknik çözümde karar değişikliği; Yeni servis geçişi zorunluluğu; Test sürecinde yazılım kalitesinden kaynaklı uzamalar; Diğer |
| 65 | `Protokol_x003a_Onay_x0020_Tarihi` | Protokol:Onay Tarihi | Protokol:Onay Tarihi | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Onay Tarihi |
| 66 | `Proje_x0020_Kodu_x003a_Durum_x00` | Proje Kodu:Durum_x00 | Proje Kodu:Durum (CT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 67 | `Proje_x0020_Kodu_x003a_Ana_x0020` | Proje Kodu:Ana_x0020 | Proje Kodu:Ana Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Sorumlu Direkt_x5 |
| 68 | `De_x011f_i_x015f_iklik_x0020_Mal` | Değişiklik Mal | Değişiklik Maliyeti | Number | Hayır |  |
| 69 | `Protokol_x003a_Protokol_x0020_On` | Protokol:Protokol On | Protokol:Protokol Onay? | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Protokol Onay? |
| 70 | `Protokol_x003a_Durum_x0020_Kodu_` | Protokol:Durum Kodu_ | Protokol:Durum Kodu (CT) | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Durum Kodu (CT0 |
| 71 | `ID` | ID | ID | Counter | Hayır |  |
| 72 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 73 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 74 | `Created` | Created | Created | DateTime | Hayır |  |
| 75 | `Author` | Author | Created By | User | Hayır |  |
| 76 | `Editor` | Editor | Modified By | User | Hayır |  |
| 77 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 78 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 79 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 80 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 81 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 82 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 83 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 84 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 85 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 86 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 87 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 88 | `Order` | Order | Order | Number | Hayır | Gizli |
| 89 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 90 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 91 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 92 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 93 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 94 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 95 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 96 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 97 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 98 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 99 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 100 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 101 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 102 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 103 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 104 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 105 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 106 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 107 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 108 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 109 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 110 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 111 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 112 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 113 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 114 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 115 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 116 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 117 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 118 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 119 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 120 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 121 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 122 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Kanal` (Choice, RadioButtons):
  - Jira/Maximo
  - Toplantı Notu
  - E-posta
- `Önemi` (Choice, Dropdown):
  - Düşük
  - Orta
  - Yüksek
- `Reddedilme Nedeni` (Choice, Dropdown):
  - Yok
  - Teknik Uygunsuzluk
  - Kapsam Dışı CR
- `Değ. Gerçekleştiği Aşama` (Choice, Dropdown):
  - Kapsam Belirleme
  - Planlama
  - Analiz
  - Tasarım
  - Yazılım
  - Uygulama Test
  - Kullanıcı Kabul Testi
  - Pilot
- `Değişiklik Sebebi` (MultiChoice, checkbox/multi):
  - Kapsam belirleme sonrası revizyon
  - Gereksinimin net olmaması
  - İş birimi yeni gereksinim
  - İş birimi karar değişikliği
  - Yeni yasal gerekçeye / mevzuata uyum
  - Bağımlı projelerdeki gecikmeler
  - Dış Firma kaynaklı faktörler
  - Proje önceliklerinin değişmesi
  - Proje planlamasının eksik yapılması
  - Kaynak Kısıtları
  - Bütçe revizyonu
  - Teknik kısıt
  - Teknik çözümde karar değişikliği
  - Yeni servis geçişi zorunluluğu
  - Test sürecinde yazılım kalitesinden kaynaklı uzamalar
  - Altyapı kapasite gereksinimleri karşılanamaması
- `Değişiklik Boyutu` (Choice, Dropdown):
  - Kapsam Belirleme Sonrası Revizyon
  - Minör
  - Majör
- `1-Değişiklik talebi baseline alınmış gereksinimlerle çelişiyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `2-İletilen değişiklik talebi ile ilişkili gereksinimler var mı?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `3-Değişiklik talebi gerçekleştirilmemesi diğer gereksinimler üzerinde etki yaratıyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `4-Değişiklik talebi gerçekleştirmenin riskleri var mı?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `5-Değişiklik talebinin gerçekleştirilmesi diğer gereksinimler üzerinde etki yaratıyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `6-Değişiklik talebi, performans gereksinimlerini ya da diğer kalite parametrelerini etkiliyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `7-Değişiklik talebi, sistem bileşenlerinin güvenliği ve güvenilirliği üzerinde kritik etkilere sebep olacak değişiklikleri tetikliyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `8-Değişiklik talebi, teknik kısıtlar ve geliştiricilerin yeterlilik düzeyi açısından uygulanabilir mi?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `9-Değişiklik talebi, geliştirme, test ve entegrasyon ortamları açısından uygun mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `10-Değişikliklerin uygulanması ve test edilmesi için araç ihtiyacı var mı? Varsa tanımlanmış mı?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `11-Değişiklik talebi, güncel proje planı üzerindeki bağımlılıklar, efor  ve maliyetlerde değişikliğe sebep oluyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `12-Değişiklik talebinin doğrulanması için prototipleme ya da diğer kullanıcı girdilerinin sağlanması gerekiyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `13-Değişiklik talebinin kabulü durumunda projede şu ana kadar gerçekleştirilen efor da kayıp olacak mı? Olacaksa ne kadar?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `14-Değişiklik talebi, ürünün birim maliyetlerinde artışa sebep olacak mı?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `15-Değişiklik talebi; proje, kalite veya eğitim planlarında değişikliğe sebep oluyor mu?` (Choice, RadioButtons):
  - Minör CR / Kapsam Belirleme Sonrası Revizyon
- `Değişiklik Sebebi(Eski)` (MultiChoice, checkbox/multi):
  - Kapsam belirleme sonrası revizyon
  - Gereksinimin net olmaması
  - İş birimi yeni gereksinim
  - İş birimi karar değişikliği
  - Yeni yasal gerekçeye / mevzuata uyum
  - Bağımlı projelerdeki gecikmeler
  - Dış Firma kaynaklı faktörler
  - Proje önceliklerinin değişmesi
  - Proje planlamasının eksik yapılması
  - Kaynak Kısıtları
  - Bütçe revizyonu
  - Teknik kısıt
  - Teknik çözümde karar değişikliği
  - Yeni servis geçişi zorunluluğu
  - Test sürecinde yazılım kalitesinden kaynaklı uzamalar
  - Diğer

---

<a id="liste-6"></a>
## 6. Direktörlükler/Birimler

- **Entity type:** DirektorluklerBirimlerList
- **GUID:** ad5ae623-85b3-476d-9382-0eb69a3cc188
- **URL:** http://pys.softtech/kby/Lists/DirektorluklerBirimler
- **Kayıt sayısı:** 128
- **Alan sayısı:** 91

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `G_x00fc_ncel` | Güncel | Güncel | Choice | Hayır | mode=RadioButtons Seçenekler: Güncel; Eski |
| 2 | `B_x00f6_l_x00fc_m` | Bölüm | Bölüm | Lookup | Evet | hedef liste=Bölümler, gösterilen alan=LinkTitleNoMenu |
| 3 | `Title` | Title | Direktörlük/Birim | Text | Evet | max=255 |
| 4 | `_x0130_K_x0020_Direkt_x00f6_rl_x` | İK Direktörl_x | İK Direktörlük Adı | Text | Hayır | max=255 |
| 5 | `Direkt_x00f6_r_x002f_Birim_x00200` | Direktör/Birim_x00200 | Direktör/Birim Müdürü | Text | Hayır | max=255 |
| 6 | `Direkt_x00f6_r` | Direktör | Direktör (isbank domain) | User | Hayır |  |
| 7 | `E_x002d_posta` | E-posta | E-Posta | Text | Evet | max=150 |
| 8 | `GMY` | GMY | GMY | Choice | Hayır | mode=Dropdown Seçenekler: --Atınç Akçayöz; Ahmet Yıldırım; Bülent Özçengel; Bürke Atilla; --Çiğdem Kılıç; --Darço Akkaranfil; --Darço Akkaranfil - Dış Kaynak; --Darço Akkaranfil - Dış Prj; Emel Özmen Şimşek; Emrah Duran; Emrah Gökçe Aygün; Esin Coşkun; --Ferit Gökbel; --Ferit Gökbel - Dış Kaynak; --Garage-Livewell-Gullseye; --Garage-Livewell-Gullseye - Dış Kaynak; --Garage-Livewell-Gullseye - Dış Prj; --Gökhanalp Arslan; --Haluk İnanmış; --Haluk İnanmış - Dış Kaynak; --Melih Murat Ertem; --Mehmet Ali Madendere; Mustafa Kaan Özen; Muzaffer Özmen; Ömer Kul; --Önder Hasan Badem; --Ümit Bilik; --Ümit Bilik - Dış Kaynak; --Ümit Bilik - Dış Prj; --Operasyonel Yönetim ve Gelişim GMY; Sabri Gökmenler; --Serdar Yılmaz; --Serkan Uman; N/A; Yasemin Çakıroğlu |
| 9 | `Portf_x00f6_y_x0020_Y_x00f6_neti0` | Portföy Yöneti0 | Yetkinlik Hattı Lideri (L) | Lookup | Evet | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 10 | `SoftTech_x002f_BT` | SoftTech/BT | SoftTech/BT | Text | Hayır | max=255 |
| 11 | `GMY_x0020__x0028_T_x0029_` | GMY (T) | GMY (T) | Calculated | Hayır | formula==GMY (sonuç: Text) |
| 12 | `Portf_x00f6_y_x0020_Y_x00f6_neti` | Portföy Yöneti | Yetkinlik Hattı Lideri (WT) | Text | Hayır | max=255 |
| 13 | `IK_org_x0020_Direkt_x00f6_rl_x00` | IK_org Direktörl_x00 | IK_org Direktörlük Kodu | Number | Hayır |  |
| 14 | `IK_org_x0020_GMY_x0020_Kodu` | IK_org GMY Kodu | IK_org GMY Kodu | Number | Hayır |  |
| 15 | `Direkt_x00f6_rl_x00fc_k_x0020_Ye` | Direktörlük Ye | Direktörlük Yetkinlik Hat ePosta | Text | Hayır | max=255 |
| 16 | `Facilitatorler` | Facilitatorler | Facilitatorler | LookupMulti | Hayır | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 17 | `Facilitatorler_x0020_ePosta_x002` | Facilitatorler ePosta_x002 | Facilitatorler ePosta (WT) | Text | Hayır | max=255 |
| 18 | `Aktif_x0020_Direkt_x00f6_rl_x00f` | Aktif Direktörl_x00f | Aktif Direktörlük | Calculated | Hayır | formula==IF(Güncel="Güncel",Title,"") (sonuç: Text) |
| 19 | `Direkt_x00f6_rl_x00fc_k_x0020__x` | Direktörlük _x | Direktörlük (WT) | Text | Hayır | max=255 |
| 20 | `Proje_x0020_Tipi` | Proje Tipi | Proje Tipi | Choice | Hayır | mode=Dropdown Seçenekler: MP; MP (Projesiz); Dış Proje; MP ve Dış Proje; Projesiz |
| 21 | `Deneyim` | Deneyim | Deneyim | Calculated | Hayır | formula==IF(SoftTech/BT="Deneyim",Title,"") (sonuç: Text) |
| 22 | `Payda_x015f__x0020_Direkt_x00f6_` | Paydaş Direktö | Paydaş Direktörlük | Calculated | Hayır | formula==IF(OR(Proje Tipi="MP",Proje Tipi="MP (Projesiz)",Proje Tipi="MP ve Dış Proje"),Title,"") (sonuç: Text) |
| 23 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 24 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 25 | `LinkTitleNoMenu` | LinkTitleNoMenu | Direktörlük/Birim | Computed | Hayır |  |
| 26 | `LinkTitle` | LinkTitle | Direktörlük/Birim | Computed | Hayır |  |
| 27 | `LinkTitle2` | LinkTitle2 | Direktörlük/Birim | Computed | Hayır | Gizli |
| 28 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 29 | `Sorumlu_x0020_Oldu_x011f_u_x0020` | Sorumlu Olduğu_x0020 | Sorumlu Olduğu Talep Sayısı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Ana Sorumlu Direkt_x |
| 30 | `Ba_x011f_l_x0131__x0020_M_x00fc_` | Bağlı Mü | Bağlı Müdürlük Sayısı | Lookup | Hayır | hedef liste=Müdürlükler-2018, gösterilen alan=Bağlı Oldu_x01 |
| 31 | `Sorumlu_x0020_Oldu_x011f_u_x00200` | Sorumlu Olduğu_x00200 | Sorumlu Olduğu Teslimat Sayısı | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Ana Sorumlu Direkt_x |
| 32 | `Sorumlu_x0020_Oldu_x011f_u_x00201` | Sorumlu Olduğu_x00201 | Sorumlu Olduğu Risk Sayısı | Lookup | Hayır | hedef liste=Riskler, gösterilen alan=Ana Sorumlu Direkt_x |
| 33 | `Sorumlu_x0020_Oldu_x011f_u_x00202` | Sorumlu Olduğu_x00202 | Sorumlu Olduğu Açık Konu Sayısı | Lookup | Hayır | hedef liste=Açık Konular, gösterilen alan=Ana Sorumlu Direkt_x |
| 34 | `M_x00fc_d_x00fc_rl_x00fc_k_x0020` | Müdürlük_x0020 | Müdürlük Sayısı | Lookup | Hayır | hedef liste=Müdürlükler-2018, gösterilen alan=Bağlı Oldu_x01 |
| 35 | `Portf_x00f6_y_x0020_Y_x00f6_neti1` | Portföy Yöneti1 | Yetkinlik Hattı Lideri: E-Posta (L) | Lookup | Hayır | hedef liste=Kişi Listesi, gösterilen alan=E-Posta |
| 36 | `WFDirekt0` | WFDirekt0 | WF_Direktorlukler | WorkflowStatus | Hayır |  |
| 37 | `WFDirekt` | WFDirekt | WF_Direktorlukler_N | WorkflowStatus | Hayır |  |
| 38 | `Facilitatorler_x003a_E_x002d_Pos` | Facilitatorler:E-Pos | Facilitatorler:E-Posta | LookupMulti | Hayır | hedef liste=Kişi Listesi, gösterilen alan=E-Posta |
| 39 | `Genel_x0020_M_x00fc_d_x00fc_r_x0` | Genel Müdür_x0 | Genel Müdür Yardımcılığı | Choice | Hayır | mode=Dropdown Seçenekler: Mevduat, Kredi, Süreç ve Ödemeler; Temel Bankacılık; Finans ve Profesyonel Hizmetler; Sermaye Piyasaları, Hazine ve Sektörel İş Çözümler; Kartlı Ödeme Sistemleri ve Kampanyalar; Dijital Bankacılık ve Uluslararası Bankacılık Çözümleri; Teknoloji, Yapay Zeka ve Sürekli İyileştirme |
| 40 | `ID` | ID | ID | Counter | Hayır |  |
| 41 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 42 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 43 | `Created` | Created | Created | DateTime | Hayır |  |
| 44 | `Author` | Author | Created By | User | Hayır |  |
| 45 | `Editor` | Editor | Modified By | User | Hayır |  |
| 46 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 47 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 48 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 49 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 50 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 51 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 52 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 53 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 54 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 55 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 56 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 57 | `Order` | Order | Order | Number | Hayır | Gizli |
| 58 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 59 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 60 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 61 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 62 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 63 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 64 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 65 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 66 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 67 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 68 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 69 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 70 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 71 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 72 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 73 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 74 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 75 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 76 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 77 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 78 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 79 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 80 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 81 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 82 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 83 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 84 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 85 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 86 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 87 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 88 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 89 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 90 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 91 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Güncel` (Choice, RadioButtons):
  - Güncel
  - Eski
- `GMY` (Choice, Dropdown):
  - --Atınç Akçayöz
  - Ahmet Yıldırım
  - Bülent Özçengel
  - Bürke Atilla
  - --Çiğdem Kılıç
  - --Darço Akkaranfil
  - --Darço Akkaranfil - Dış Kaynak
  - --Darço Akkaranfil - Dış Prj
  - Emel Özmen Şimşek
  - Emrah Duran
  - Emrah Gökçe Aygün
  - Esin Coşkun
  - --Ferit Gökbel
  - --Ferit Gökbel - Dış Kaynak
  - --Garage-Livewell-Gullseye
  - --Garage-Livewell-Gullseye - Dış Kaynak
  - --Garage-Livewell-Gullseye - Dış Prj
  - --Gökhanalp Arslan
  - --Haluk İnanmış
  - --Haluk İnanmış - Dış Kaynak
  - --Melih Murat Ertem
  - --Mehmet Ali Madendere
  - Mustafa Kaan Özen
  - Muzaffer Özmen
  - Ömer Kul
  - --Önder Hasan Badem
  - --Ümit Bilik
  - --Ümit Bilik - Dış Kaynak
  - --Ümit Bilik - Dış Prj
  - --Operasyonel Yönetim ve Gelişim GMY
  - Sabri Gökmenler
  - --Serdar Yılmaz
  - --Serkan Uman
  - N/A
  - Yasemin Çakıroğlu
- `Proje Tipi` (Choice, Dropdown):
  - MP
  - MP (Projesiz)
  - Dış Proje
  - MP ve Dış Proje
  - Projesiz
- `Genel Müdür Yardımcılığı` (Choice, Dropdown):
  - Mevduat, Kredi, Süreç ve Ödemeler
  - Temel Bankacılık
  - Finans ve Profesyonel Hizmetler
  - Sermaye Piyasaları, Hazine ve Sektörel İş Çözümler
  - Kartlı Ödeme Sistemleri ve Kampanyalar
  - Dijital Bankacılık ve Uluslararası Bankacılık Çözümleri
  - Teknoloji, Yapay Zeka ve Sürekli İyileştirme

---

<a id="liste-7"></a>
## 7. Facilitator Listesi

- **Entity type:** Facilitator_x0020_ListesiList
- **GUID:** cf081532-d471-4223-b4e1-821566bccc4f
- **URL:** http://pys.softtech/kby/Lists/Facilitator Listesi
- **Kayıt sayısı:** 49
- **Alan sayısı:** 66

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Direkt_x00f6_rl_x00fc_k` | Direktörlük | Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Title |
| 2 | `Facilitator` | Facilitator | Facilitator | LookupMulti | Hayır | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 3 | `A_x00e7__x0131_klama` | Açıklama | Açıklama | Note | Hayır |  |
| 4 | `Title` | Title | Title | Text | Hayır | max=255 |
| 5 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 6 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 7 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 8 | `Facilitator_x003a_E_x002d_Posta` | Facilitator:E-Posta | Facilitator:E-Posta | LookupMulti | Hayır | hedef liste=Kişi Listesi, gösterilen alan=E-Posta |
| 9 | `WFFacili` | WFFacili | WF_Facilitator | WorkflowStatus | Hayır |  |
| 10 | `Facilitator_x0020_ePosta_x0020__` | Facilitator ePosta _ | Facilitator ePosta (WT) | Note | Hayır |  |
| 11 | `Direkt_x00f6_rl_x00fc_k_x003a_Fa` | Direktörlük:Fa | Direktörlük:Facilitatorler ePosta (WT) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Facilitatorler ePosta_x002 |
| 12 | `ID` | ID | ID | Counter | Hayır |  |
| 13 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 14 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 15 | `Created` | Created | Created | DateTime | Hayır |  |
| 16 | `Author` | Author | Created By | User | Hayır |  |
| 17 | `Editor` | Editor | Modified By | User | Hayır |  |
| 18 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 19 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 20 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 21 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 22 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 23 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 24 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 25 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 26 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 27 | `LinkTitleNoMenu` | LinkTitleNoMenu | Title | Computed | Hayır |  |
| 28 | `LinkTitle` | LinkTitle | Title | Computed | Hayır |  |
| 29 | `LinkTitle2` | LinkTitle2 | Title | Computed | Hayır | Gizli |
| 30 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 31 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 32 | `Order` | Order | Order | Number | Hayır | Gizli |
| 33 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 34 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 35 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 36 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 37 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 38 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 39 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 40 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 41 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 42 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 43 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 44 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 45 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 46 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 47 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 48 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 49 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 50 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 51 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 52 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 53 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 54 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 55 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 56 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 57 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 58 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 59 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 60 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 61 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 62 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 63 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 64 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 65 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 66 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

---

<a id="liste-8"></a>
## 8. İş İzin Eğitim Günleri

- **Entity type:** Zin_x0020_Eitim_x0020_GnleriList
- **GUID:** d4910139-feac-436f-8c75-2cdc5e9a1d56
- **URL:** http://pys.softtech/kby/Lists/zin Eitim Gnleri
- **Kayıt sayısı:** 24
- **Alan sayısı:** 67

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 2 | `Title` | Title | Title | Text | Hayır | max=255 |
| 3 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 4 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 5 | `Ay` | Ay | Ay | Choice | Evet | mode=Dropdown Seçenekler: Ocak; Şubat; Mart; Nisan; Mayıs; Haziran; Temmuz; Ağustos; Eylül; Ekim; Kasım; Aralık |
| 6 | `Y_x0131_l` | Yıl | Yıl | Choice | Hayır | mode=RadioButtons Seçenekler: 2026; 2027 |
| 7 | `_x0130_zinE_x011f_itimOran_x0131` | İzinEğitimOran_x0131 | İzinEğitimOranı | Number | Hayır |  |
| 8 | `_x00c7_al_x0131__x015f_ma_x0020_` | Çalışma  | Çalışma Günü | Number | Hayır |  |
| 9 | `_x00c7_al_x0131__x015f_an_x0020_` | Çalışan  | İzinEğitimGun | Calculated | Hayır | formula==İzinEğitimOran_x0131*Çalışma  (sonuç: Number) |
| 10 | `Proje_x0020_Kapasitesi` | Proje Kapasitesi | Proje Kapasitesi | Calculated | Hayır | formula==Çalışma -(Çalışma *İzinEğitimOran_x0131) (sonuç: Number) |
| 11 | `ProjeKapasitesi2` | ProjeKapasitesi2 | ProjeKapasitesi2 | Number | Hayır |  |
| 12 | `_x003e_eyrek` | >eyrek | Çeyrek | Choice | Hayır | mode=Dropdown Seçenekler: Q1; Q2; Q3; Q4 |
| 13 | `ID` | ID | ID | Counter | Hayır |  |
| 14 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 15 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 16 | `Created` | Created | Created | DateTime | Hayır |  |
| 17 | `Author` | Author | Created By | User | Hayır |  |
| 18 | `Editor` | Editor | Modified By | User | Hayır |  |
| 19 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 20 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 21 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 22 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 23 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 24 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 25 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 26 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 27 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 28 | `LinkTitleNoMenu` | LinkTitleNoMenu | Title | Computed | Hayır |  |
| 29 | `LinkTitle` | LinkTitle | Title | Computed | Hayır |  |
| 30 | `LinkTitle2` | LinkTitle2 | Title | Computed | Hayır | Gizli |
| 31 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 32 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 33 | `Order` | Order | Order | Number | Hayır | Gizli |
| 34 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 35 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 36 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 37 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 38 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 39 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 40 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 41 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 42 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 43 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 44 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 45 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 46 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 47 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 48 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 49 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 50 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 51 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 52 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 53 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 54 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 55 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 56 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 57 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 58 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 59 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 60 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 61 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 62 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 63 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 64 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 65 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 66 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 67 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Ay` (Choice, Dropdown):
  - Ocak
  - Şubat
  - Mart
  - Nisan
  - Mayıs
  - Haziran
  - Temmuz
  - Ağustos
  - Eylül
  - Ekim
  - Kasım
  - Aralık
- `Yıl` (Choice, RadioButtons):
  - 2026
  - 2027
- `Çeyrek` (Choice, Dropdown):
  - Q1
  - Q2
  - Q3
  - Q4

---

<a id="liste-9"></a>
## 9. Kazanımlar

- **Entity type:** KazanmlarList
- **GUID:** bac40fe7-3402-403a-a8a5-5fe23f5c710a
- **URL:** http://pys.softtech/kby/Lists/Kazanmlar
- **Kayıt sayısı:** 14128
- **Alan sayısı:** 115

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Talep` | Talep | Talep (L) | Lookup | Evet | hedef liste=KMB Talepleri, gösterilen alan=Aktif Talep |
| 2 | `Title` | Title | Kazanım | Text | Evet | max=255 |
| 3 | `A_x00e7__x0131_klama` | Açıklama | Açıklama | Note | Evet |  |
| 4 | `Hedef_x0020_Tarih` | Hedef Tarih | Hedef Tarih | DateTime | Evet | format=DateOnly |
| 5 | `Teslimat` | Teslimat | Teslimat | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Kodu&Ad_x01 |
| 6 | `_x0130_lgili_x0020_Teknik_x0020_` | İlgili Teknik  | İlgili Teknik Borç/Mimari İstisna | Lookup | Hayır | hedef liste=Teknik Borç ve Mimari İstisnalar, gösterilen alan=ID – Adı |
| 7 | `Durum` | Durum | Durum | Choice | Hayır | mode=Dropdown Seçenekler: Güncel; Baseline |
| 8 | `Ger_x00e7_ekle_x015f_en_x0020_Ka` | Gerçekleşen Ka | Gerçekleşen Kazanım Notu | Note | Hayır |  |
| 9 | `Ka_x00e7__x0020_kere_x0020_Basel` | Kaç kere Basel | Kaç Kere Baseline Alındı? | Number | Hayır |  |
| 10 | `Son_x0020_Baseline_x0020_Tarihi` | Son Baseline Tarihi | Son Baseline Tarihi | DateTime | Hayır | format=DateOnly |
| 11 | `Kazan_x0131_m_x0020_A_x00e7__x01` | Kazanım Aç_x01 | Açıklama (BL) | Note | Hayır |  |
| 12 | `Hedef_x0020_Tarih_x0020__x0028_B` | Hedef Tarih (B | Hedef Tarih (BL) | DateTime | Hayır | format=DateOnly |
| 13 | `Teslimat_x0020_No_x0020__x0028_B` | Teslimat No (B | Teslimat No (BL) | Text | Hayır | max=255 |
| 14 | `Teslimat_x0020_Ad_x0131__x0020__` | Teslimat Adı _ | Teslimat Adı (BL) | Text | Hayır | max=255 |
| 15 | `A_x00e7__x0131_klama_x0020__x002` | Açıklama _x002 | Açıklama (İlk BL) | Note | Hayır |  |
| 16 | `Hedef_x0020_Tarih_x0020__x0028__` | Hedef Tarih (_ | Hedef Tarih (İlk BL) | DateTime | Hayır | format=DateOnly |
| 17 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 18 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 19 | `LinkTitleNoMenu` | LinkTitleNoMenu | Kazanım | Computed | Hayır |  |
| 20 | `LinkTitle` | LinkTitle | Kazanım | Computed | Hayır |  |
| 21 | `LinkTitle2` | LinkTitle2 | Kazanım | Computed | Hayır | Gizli |
| 22 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 23 | `Teslimat_x003a_Teslimat_x0020_Ad` | Teslimat:Teslimat Ad | Teslimat:Adı | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Adı |
| 24 | `Talep_x0020__x0028_L_x0029__x0030` | Talep (L)_x0030 | Talep (L):Talep Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Adı |
| 25 | `Talep_x0020__x0028_L_x0029__x003` | Talep (L)_x003 | Talep (L):KMB Öncelik Sırası | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Öncelik S_ |
| 26 | `Talep_x0020__x0028_L_x0029__x0031` | Talep (L)_x0031 | Talep (L):KMB Talep Tipi (CT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Tipi_x0020 |
| 27 | `Talep_x0020__x0028_L_x0029__x0032` | Talep (L)_x0032 | Talep (L):Proje Kodu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Kodu (W_ |
| 28 | `Talep_x0020__x0028_L_x0029__x0033` | Talep (L)_x0033 | Talep (L):Talep Kodu (linked to item) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=LinkTitleNoMenu |
| 29 | `Talep_x0020__x0028_L_x0029__x0034` | Talep (L)_x0034 | Talep (L):Talepten Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir3 |
| 30 | `Teslimat_x0020_No_x0020__x0028__` | Teslimat No (_ | Teslimat No (İlk BL) | Text | Hayır | max=255 |
| 31 | `Teslimat_x0020_Ad_x0131__x0020__0` | Teslimat Adı _0 | Teslimat Adı (İlk BL) | Text | Hayır | max=255 |
| 32 | `WFKazani` | WFKazani | WF_Kazanim | WorkflowStatus | Hayır |  |
| 33 | `Teslimat_x003a_Yay_x002e__x0020_` | Teslimat:Yay.  | Teslimat:Yay. Bitiş (BL) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Yaygınlaştırma |
| 34 | `Teslimat_x003a_A_x015f_amas_x013` | Teslimat:Aşamas_x013 | Teslimat:Aşaması (C) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Aşaması _x0028 |
| 35 | `Teslimat_x003a_Teslimat_x0020_20` | Teslimat:Teslimat 20 | Teslimat:Teslimat 2020 Banka MP Dahil Mi | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat 2017 MP_x00 |
| 36 | `Kazan_x0131_m_x0131_n_x0020_Ait_` | Kazanımın Ait_ | Kazanımın Ait Olduğu Birleştirilen Talep | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Birleştirilmiş_x0020 |
| 37 | `Birle_x015f_tirilen_x0020_Talep_` | Birleştirilen Talep_ | Birleştirilen Talep (BL) | Text | Hayır | max=255 |
| 38 | `Kazan_x0131_m_x0020__x0028_Eski_` | Kazanım (Eski_ | Kazanım (Onceki) | Text | Hayır | max=255 |
| 39 | `Kazan_x0131_m_x0020_Tipi` | Kazanım Tipi | Kazanım Tipi | Choice | Evet | mode=Dropdown Seçenekler: Ürün Zenginleştirme/Deneyim İyileştirme; Yasal Zorunluluk; Teknik Zorunluluk; Bulgu Çözümü; İş Sürekliliği; Sürdürülebilir Kalkınma; Definition of Done (DOD) |
| 40 | `ID_x0020_No` | ID No | ID No | Text | Hayır | max=255 |
| 41 | `Kazan_x0131_m_x0131_n_x0020_Ait_0` | Kazanımın Ait_0 | Kazanımın Ait Olduğu Birleştirilen Talep:Birleştirilmiş Talepler | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Birleştirilmiş_x0020 |
| 42 | `Kazan_x0131_m_x0131_n_x0020_Ait_1` | Kazanımın Ait_1 | Kazanımın Ait Olduğu Birleştirilen Talep:KMB Talep Tipi (CT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Tipi_x0020 |
| 43 | `Kazan_x0131_m_x0020_Durumu` | Kazanım Durumu | Kazanım Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Aktif; Pasif |
| 44 | `OKR_x0020_ID` | OKR ID | OKR ID | Text | Hayır | max=255 |
| 45 | `Kazan_x0131_m_x0020_Raporlanabil` | Kazanım Raporlanabil | Kazanım Raporlanabilir Önemde mi? | Choice | Evet | mode=Dropdown Seçenekler: Kritik - Yönetim Kuruluna Raporlanabilir; Yüksek - Softtech İcraya Raporlanabilir; Orta |
| 46 | `Teslimat_x003a_Yayg_x0131_nla_x0` | Teslimat:Yaygınla_x0 | Teslimat:Yaygınlaşma Bitiş (Güncel) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Yaygınlaştırma0 |
| 47 | `Talep_x0020__x0028_L_x0029__x0035` | Talep (L)_x0035 | Talep (L):Program (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Program (BL) |
| 48 | `Talep_x0020__x0028_L_x0029__x0036` | Talep (L)_x0036 | Talep (L):Portföy (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Portföy (BL_x0 |
| 49 | `Talep_x0020__x0028_L_x0029__x0037` | Talep (L)_x0037 | Talep (L):Proje Adı (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Adı _x00 |
| 50 | `Kazan_x0131_m_x0020_Tamamland_x0` | Kazanım Tamamland_x0 | Kazanım Tamamlandı mı? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 51 | `Teslimat_x003a_YHL_x0028_WT_x002` | Teslimat:YHL(WT_x002 | Teslimat:YHL(WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=YHL(WT) |
| 52 | `Teslimat_x003a__x0130_li_x015f_k` | Teslimat:İlişk | Teslimat:İlişkili Talep (WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=İlişkili Talep0 |
| 53 | `Teslimat_x003a__x0130_li_x015f_k0` | Teslimat:İlişk0 | Teslimat:İlişkili Talep Sahibi Bölüm (WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=İlişkili Talep2 |
| 54 | `Teslimat_x003a_Teslimat_x0020_An` | Teslimat:Teslimat An | Teslimat:Teslimat Ana Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Ana Sorumlu |
| 55 | `Teslimat_x003a_Aktif_x0020_Tesli` | Teslimat:Aktif Tesli | Teslimat:Aktif Teslimat | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Aktif Teslimat |
| 56 | `Talep_x0020__x0028_L_x0029__x0038` | Talep (L)_x0038 | Talep (L):Proje Yöneticisi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Yöneticisi_x00 |
| 57 | `Teslimat_x003a_M_x00fc__x015f_te` | Teslimat:Müşte | Teslimat:Müşteri (V) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Müşteri _x0028 |
| 58 | `Teslimat_x003a_PY_x0028_WT_x0029` | Teslimat:PY(WT_x0029 | Teslimat:PY(WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=PY(WT) |
| 59 | `Teslimat_x003a_Proje_x0020_Kodu_` | Teslimat:Proje Kodu_ | Teslimat:Proje Kodu (WT) | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Proje Kodu (WT |
| 60 | `_x0130_li_x015f_kili_x0020_Ba_x0` | İlişkili Ba_x0 | İlişkili Bağımlılık | Lookup | Hayır | hedef liste=Bağımlılıklar, gösterilen alan=LinkTitleNoMenu |
| 61 | `_x0130_li_x015f_kili_x0020_Ba_x00` | İlişkili Ba_x00 | İlişkili Bağımlılık:Bağımlılık Kısa Ad | Lookup | Hayır | hedef liste=Bağımlılıklar, gösterilen alan=Title |
| 62 | `_x0130_li_x015f_kili_x0020_Ba_x01` | İlişkili Ba_x01 | İlişkili Bağımlılık:Hedef Tarih | Lookup | Hayır | hedef liste=Bağımlılıklar, gösterilen alan=Hedef Tarih |
| 63 | `_x0130_li_x015f_kili_x0020_Ba_x02` | İlişkili Ba_x02 | İlişkili Bağımlılık:Proje Kodu (W) | Lookup | Hayır | hedef liste=Bağımlılıklar, gösterilen alan=Proje Kodu (W_ |
| 64 | `ID` | ID | ID | Counter | Hayır |  |
| 65 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 66 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 67 | `Created` | Created | Created | DateTime | Hayır |  |
| 68 | `Author` | Author | Created By | User | Hayır |  |
| 69 | `Editor` | Editor | Modified By | User | Hayır |  |
| 70 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 71 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 72 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 73 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 74 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 75 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 76 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 77 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 78 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 79 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 80 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 81 | `Order` | Order | Order | Number | Hayır | Gizli |
| 82 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 83 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 84 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 85 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 86 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 87 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 88 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 89 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 90 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 91 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 92 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 93 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 94 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 95 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 96 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 97 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 98 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 99 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 100 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 101 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 102 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 103 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 104 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 105 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 106 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 107 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 108 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 109 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 110 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 111 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 112 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 113 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 114 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 115 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Durum` (Choice, Dropdown):
  - Güncel
  - Baseline
- `Kazanım Tipi` (Choice, Dropdown):
  - Ürün Zenginleştirme/Deneyim İyileştirme
  - Yasal Zorunluluk
  - Teknik Zorunluluk
  - Bulgu Çözümü
  - İş Sürekliliği
  - Sürdürülebilir Kalkınma
  - Definition of Done (DOD)
- `Kazanım Durumu` (Choice, Dropdown):
  - Aktif
  - Pasif
- `Kazanım Raporlanabilir Önemde mi?` (Choice, Dropdown):
  - Kritik - Yönetim Kuruluna Raporlanabilir
  - Yüksek - Softtech İcraya Raporlanabilir
  - Orta
- `Kazanım Tamamlandı mı?` (Choice, Dropdown):
  - Evet
  - Hayır

---

<a id="liste-10"></a>
## 10. Kesit Karşılaştırma

- **Entity type:** Kesit_x0020_KarlatrmaList
- **GUID:** 4eeadcb1-d1fa-4110-89e1-8ac63cdf402f
- **URL:** http://pys.softtech/kby/Lists/Kesit Karlatrma
- **Kayıt sayısı:** 44
- **Alan sayısı:** 63

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Yap_x0131_lacak_x0020__x0130__x0` | Yapılacak İ_x0 | Yapılacak İşi Seçiniz | Choice | Evet | mode=Dropdown Seçenekler: Kesit Karşılaştırma - Softtech; Kesit Karşılaştırma - Softtech+BT |
| 2 | `_x0130__x015f_lem_x0020_Durumu` | İşlem Durumu | İşlem Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Bekliyor; Tamamlandı |
| 3 | `_x0130_lk_x0020_Kesit_x0020_Ay_x` | İlk Kesit Ay_x | İlk Kesit Ayı | Choice | Evet | mode=Dropdown Seçenekler: 202401; 202402; 202403; 202404; 202405; 202406; 202407; 202408; 202409; 202410; 202411; 202412; 202501; 202502; 202503; 202504; 202505; 202506; 202507; 202508; 202509; 202510; 202511; 202512; 202601; 202602; 202603; 202604; 202605; 202606; 202607; 202608; 202609; 202610; 202611; 202612 |
| 4 | `_x0130_kinci_x0020_Kesit_x0020_A` | İkinci Kesit A | İkinci Kesit Ayı | Choice | Evet | mode=Dropdown Seçenekler: 202401; 202402; 202403; 202404; 202405; 202406; 202407; 202408; 202409; 202410; 202411; 202412; 202501; 202502; 202503; 202504; 202505; 202506; 202507; 202508; 202509; 202510; 202511; 202512; 202601; 202602; 202603; 202604; 202605; 202606; 202607; 202608; 202609; 202610; 202611; 202612 |
| 5 | `Title` | Title | Not | Text | Hayır | max=255 |
| 6 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 7 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 8 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 9 | `LinkTitleNoMenu` | LinkTitleNoMenu | Not | Computed | Hayır |  |
| 10 | `LinkTitle` | LinkTitle | Not | Computed | Hayır |  |
| 11 | `LinkTitle2` | LinkTitle2 | Not | Computed | Hayır | Gizli |
| 12 | `ID` | ID | ID | Counter | Hayır |  |
| 13 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 14 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 15 | `Created` | Created | Created | DateTime | Hayır |  |
| 16 | `Author` | Author | Created By | User | Hayır |  |
| 17 | `Editor` | Editor | Modified By | User | Hayır |  |
| 18 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 19 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 20 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 21 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 22 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 23 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 24 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 25 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 26 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 27 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 28 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 29 | `Order` | Order | Order | Number | Hayır | Gizli |
| 30 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 31 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 32 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 33 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 34 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 35 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 36 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 37 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 38 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 39 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 40 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 41 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 42 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 43 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 44 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 45 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 46 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 47 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 48 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 49 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 50 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 51 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 52 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 53 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 54 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 55 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 56 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 57 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 58 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 59 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 60 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 61 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 62 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 63 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Yapılacak İşi Seçiniz` (Choice, Dropdown):
  - Kesit Karşılaştırma - Softtech
  - Kesit Karşılaştırma - Softtech+BT
- `İşlem Durumu` (Choice, Dropdown):
  - Bekliyor
  - Tamamlandı
- `İlk Kesit Ayı` (Choice, Dropdown):
  - 202401
  - 202402
  - 202403
  - 202404
  - 202405
  - 202406
  - 202407
  - 202408
  - 202409
  - 202410
  - 202411
  - 202412
  - 202501
  - 202502
  - 202503
  - 202504
  - 202505
  - 202506
  - 202507
  - 202508
  - 202509
  - 202510
  - 202511
  - 202512
  - 202601
  - 202602
  - 202603
  - 202604
  - 202605
  - 202606
  - 202607
  - 202608
  - 202609
  - 202610
  - 202611
  - 202612
- `İkinci Kesit Ayı` (Choice, Dropdown):
  - 202401
  - 202402
  - 202403
  - 202404
  - 202405
  - 202406
  - 202407
  - 202408
  - 202409
  - 202410
  - 202411
  - 202412
  - 202501
  - 202502
  - 202503
  - 202504
  - 202505
  - 202506
  - 202507
  - 202508
  - 202509
  - 202510
  - 202511
  - 202512
  - 202601
  - 202602
  - 202603
  - 202604
  - 202605
  - 202606
  - 202607
  - 202608
  - 202609
  - 202610
  - 202611
  - 202612

---

<a id="liste-11"></a>
## 11. Kişi Listesi

- **Entity type:** KisiListesiList
- **GUID:** 301f7b8a-2012-4f8a-b41c-9dd2b335db33
- **URL:** http://pys.softtech/kby/Lists/KisiListesi
- **Kayıt sayısı:** 470
- **Alan sayısı:** 79

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 2 | `Title` | Title | Tam Ad | Text | Evet | max=255 |
| 3 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 4 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 5 | `E_x002d_Posta` | E-Posta | E-Posta | Text | Hayır | max=150 |
| 6 | `LinkTitleNoMenu` | LinkTitleNoMenu | Tam Ad | Computed | Hayır |  |
| 7 | `LinkTitle` | LinkTitle | Tam Ad | Computed | Hayır |  |
| 8 | `LinkTitle2` | LinkTitle2 | Tam Ad | Computed | Hayır | Gizli |
| 9 | `Isbank_x0020_Domain` | Isbank Domain | Isbank Domain | User | Hayır |  |
| 10 | `Durum` | Durum | Durum | Choice | Hayır | mode=RadioButtons Seçenekler: Aktif; Pasif |
| 11 | `Aktif_x0020_Ki_x015f_i` | Aktif Kişi | Aktif Kişi | Calculated | Hayır | formula==IF(Durum="Aktif",Title,"") (sonuç: Text) |
| 12 | `_x00c7_al_x0131__x015f__x0131_la` | Çalışıla | Çalışılan Proje | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Title |
| 13 | `_x00c7_al_x0131__x015f__x0131_la0` | Çalışıla0 | Çalışılan Proje:Proje Kodu&Adı | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Proje Kodu&Adı |
| 14 | `M_x00fc_d_x00fc_rl_x00fc_k` | Müdürlük | Müdürlük | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Müdürlük_x0020 |
| 15 | `M_x00fc_d_x00fc_rl_x00fc_k_x003a` | Müdürlük_x003a | Müdürlük:Bağlı Olduğu Direktörlük (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Bağlı Oldu_x014 |
| 16 | `M_x00fc_d_x00fc_rl_x00fc_k_x003a0` | Müdürlük_x003a0 | Müdürlük:IK Org. Direktörlüğü (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=IK Org. Direkt0 |
| 17 | `M_x00fc_d_x00fc_rl_x00fc_k_x003a1` | Müdürlük_x003a1 | Müdürlük:Kaynak Tipi (WT) | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Kaynak Tipi (W |
| 18 | `D_x0131__x015f__x0020_Kaynak_x00` | Dış Kaynak_x00 | Dış Kaynak Sicil Bilgisi | Text | Hayır | max=255 |
| 19 | `_x00c7_al_x0131__x015f_ma_x0020_` | Çalışma  | Çalışma Oranı | Number | Hayır |  |
| 20 | `_x00c7_al_x0131__x015f__x0131_la1` | Çalışıla1 | Çalışılan Proje:Proje Yöneticisi (WT) | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 21 | `M_x00fc_d_x00fc_rl_x00fc_k_x003a2` | Müdürlük_x003a2 | Müdürlük:Firma | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Firma |
| 22 | `Notlar` | Notlar | Notlar | Note | Hayır |  |
| 23 | `Ba_x015f_lang_x0131__x00e7_` | Başlangıç | Başlangıç | DateTime | Hayır | format=DateOnly |
| 24 | `Kategori` | Kategori | Kategori | Choice | Hayır | mode=Dropdown Seçenekler: Müdürlük Eksik; Kaynak Kiralama; Kapsam Dışı; Dış Proje Yok |
| 25 | `Biti_x015f_` | Bitiş | Bitiş | DateTime | Hayır | format=DateOnly |
| 26 | `_x00c7_al_x0131__x015f__x0131_la2` | Çalışıla2 | Çalışılan Proje:Ana Sorumlu Direktörlük (WT) | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Ana Sorumlu Direkt_x5 |
| 27 | `Firma` | Firma | Firma | Lookup | Hayır | hedef liste=Dış Firma, gösterilen alan=LinkTitleNoMenu |
| 28 | `ID` | ID | ID | Counter | Hayır |  |
| 29 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 30 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 31 | `Created` | Created | Created | DateTime | Hayır |  |
| 32 | `Author` | Author | Created By | User | Hayır |  |
| 33 | `Editor` | Editor | Modified By | User | Hayır |  |
| 34 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 35 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 36 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 37 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 38 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 39 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 40 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 41 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 42 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 43 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 44 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 45 | `Order` | Order | Order | Number | Hayır | Gizli |
| 46 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 47 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 48 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 49 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 50 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 51 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 52 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 53 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 54 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 55 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 56 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 57 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 58 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 59 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 60 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 61 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 62 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 63 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 64 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 65 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 66 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 67 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 68 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 69 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 70 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 71 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 72 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 73 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 74 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 75 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 76 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 77 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 78 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 79 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Durum` (Choice, RadioButtons):
  - Aktif
  - Pasif
- `Kategori` (Choice, Dropdown):
  - Müdürlük Eksik
  - Kaynak Kiralama
  - Kapsam Dışı
  - Dış Proje Yok

---

<a id="liste-12"></a>
## 12. KMB Talepleri

- **Entity type:** KMBTalepleriList
- **GUID:** 962fdbac-40a5-43e9-abfc-11bc64387071
- **URL:** http://pys.softtech/kby/Lists/KMBTalepleri
- **Kayıt sayısı:** 3776
- **Alan sayısı:** 206

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Program_x0020_Ad_x0131_` | Program Adı | Proje Program Adı | Lookup | Hayır | hedef liste=Program, gösterilen alan=Aktif Program |
| 2 | `Talebin_x0020_Olgunluk_x0020_Sev` | Talebin Olgunluk Sev | Talebin Olgunluk Seviyesi | Choice | Hayır | mode=Dropdown Seçenekler: 0; 1; 2; 3; 4; 5 |
| 3 | `KMB_x0020_Talep_x0020_Durumu` | KMB Talep Durumu | Talep Tipi | Choice | Hayır | mode=Dropdown Seçenekler: Ana Talep; Birleştirildi |
| 4 | `Ba_x011f_l_x0131__x0020_Oldu_x01` | Bağlı Oldu_x01 | Ana Talep | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Ana Talep |
| 5 | `Sonraki_x0020_MP_x2019_ye_x0020_` | Sonraki MP’ye  | Sonraki MP’ye Devam Eden/Kalan İşler Açıklama | Note | Hayır |  |
| 6 | `Talebin_x0020_Projesi_x0020_Kapa` | Talebin Projesi Kapa | Talebin Projesi Kapatılıp Yeni Proje Açılacak | Boolean | Hayır |  |
| 7 | `Ana_x0020_Sorumlu_x0020_Bilgisi_` | Ana Sorumlu Bilgisi_ | Ana Sorumlu Bilgisi Teyit Edildi mi? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 8 | `Ana_x0020_Sorumlu_x0020_Direkt_x` | Ana Sorumlu Direkt_x | Talepten Sorumlu Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Aktif Direktörl_x00f |
| 9 | `Talep_x0020_Planlama_x0020_Durum` | Talep Planlama Durum | Talep Planlama Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Planlandı; Planlanmadı |
| 10 | `Planlanamama_x002f_Taahh_x00fc_t` | Planlanamama/Taahhüt | Planlanamama/Taahhüt Verilememe Sebebi | Choice | Hayır | mode=Dropdown Seçenekler: Ana sorumlu kapasite doluluğu; Paydaş kapasite doluluğu; Ana sorumlu ve paydaş kapasite doluluğu; Paydaş taahhüdü alınamadı; Talep içeriği net değil; Dış firma bagımlılığı; Teknik bağımlılık; Talepten vazgeçildi; Değerlendirme yapılamadı; Sahiplik bilgisi netleşemedi; Yetkinlik eksikliği |
| 11 | `Talebin_x0020_Planlanmas_x0131__` | Talebin Planlanması_ | Talebin Planlanması İçin Gerekli Minimum Koşul | Note | Hayır |  |
| 12 | `Talep_x0020_Bulgu_x0020_T_x00fc_` | Talep Bulgu Tü | Talep Bulgu Türü | Choice | Hayır | mode=Dropdown Seçenekler: KD; KZ |
| 13 | `Bulgu_x0020_No` | Bulgu No | Bulgu No | Text | Hayır | max=255 |
| 14 | `Bulgu_x0020_A_x00e7__x0131_klama` | Bulgu Açıklama | Bulgu Açıklama | Note | Hayır |  |
| 15 | `Bulgu_x0020_Hedef_x0020_Biti_x01` | Bulgu Hedef Biti_x01 | Bulgu Hedef Bitiş | DateTime | Hayır | format=DateOnly |
| 16 | `Planlama_x0020_Notlar` | Planlama Notlar | Planlama Notlar | Note | Hayır |  |
| 17 | `Payda_x015f__x0020_Direkt_x00f6_` | Paydaş Direktö | Paydaş Direktörlük | Choice | Hayır | mode=RadioButtons Seçenekler: Yok; Var |
| 18 | `Talebin_x0020_Payda_x015f__x0020` | Talebin Paydaş_x0020 | Talebin Paydaş Direktörlükleri | LookupMulti | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Paydaş Direktö |
| 19 | `Payda_x015f_lar_x0020_ile_x0020_` | Paydaşlar ile  | Paydaşlar ile Görüşüldü | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 20 | `Payda_x015f_lar_x0020__x0130__x0` | Paydaşlar İ_x0 | Paydaşlar İçin Açıklama | Note | Hayır |  |
| 21 | `Plateau_x0020_Ba_x011f__x0131_ml` | Plateau Bağıml | Plateau Bağımlılıkları | MultiChoice | Hayır | mode=Multi Seçenekler: Plateau Bağımlılığı Yoktur; Sadece Plateau Support İhtiyacı Vardır; Önyüz - Plateau Studio; Önyüz - Plateau Studio Mobil; Önyüz - Plateau Studio (Process); Önyüz - Plateau Superapp; Önyüz - Plateau Symphony; Önyüz - Plateau Service Designer; Platform - Plateau Framework (Java); Platform - Plateau Framework (.Net); Platform - Plateau Framework Services (Parameter, .NET, Symphony, Metadata, Reporting, DYS vb.); Platform - Plateau API Gateway/Edge; Platform - Plateau IAM; Platform - Plateau Notification; Platform - Plateau Rise Framework; Plateau Diğer |
| 22 | `Yetkinlikler` | Yetkinlikler | Yetkinlikler | MultiChoice | Hayır | mode=Multi Seçenekler: .Net; Agile Development; Android; Angular JS; API  REST; COBOL; Data Science; DB2; DevOps (CI/CD); IOS; Java; Javascript; Machine Learning; MCM; Microservices; MSSQL; PEGA; PL/SQL; Python; Rally; SOA  Service Oriented; Spring Boot; SQL; Test Automation (UI & Service); Vue.js; WebMethods; Diğer |
| 23 | `Di_x011f_er` | Diğer | Diğer Yetkinlik | Text | Hayır | max=255 |
| 24 | `_x0031__x002e__x0009_Standart_x0` | 1.	Standart_x0 | Standart Dışı Donanım/Altyapı İhtiyacı Var mı? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 25 | `Y_x00fc_ksek_x0020_Kaynak_x002f_` | Yüksek Kaynak/ | Yüksek Kaynak/Kapasite İhtiyacı Var mı? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 26 | `Donan_x0131_m_x002f_Altyap_x0131` | Donanım/Altyap_x0131 | Donanım/Altyapı/Kapasite İhtiyacının Olgunluk Seviyesi Nedir? | Choice | Hayır | mode=Dropdown Seçenekler: Yüksek; Orta; Düşük |
| 27 | `Proje_x0020_D_x00f6_n_x00fc__x01` | Proje Dönü_x01 | Proje Dönüşüm Durumu | Note | Hayır |  |
| 28 | `BT_x0020_Altyap_x0131__x0020__x0` | BT Altyapı _x0 | BT Altyapı İhtiyaçları Detay Açıklama | Note | Hayır |  |
| 29 | `Proje_x0020_D_x00f6_n_x00fc__x010` | Proje Dönü_x010 | Proje Dönüşüm Gecikme MP Etkisi | Note | Hayır |  |
| 30 | `Title` | Title | Talep Kodu | Text | Hayır | max=255 |
| 31 | `KMB_x0020_Talep_x0020_Ad_x0131_` | KMB Talep Adı | Talep Adı | Text | Hayır | max=255 |
| 32 | `Proje_x0020_Kodu` | Proje Kodu | Proje Kodu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 33 | `Talep_x0020_No` | Talep No | Jira Talep No | Text | Hayır | max=255 |
| 34 | `_x0130__x015f__x0020_Birimi_x0020` | İş Birimi_x0020 | Talep Sahibi Bölüm | LookupMulti | Hayır | hedef liste=Bölümler, gösterilen alan=Title |
| 35 | `Ana_x0020_Uygulama_x0020_Kodu` | Ana Uygulama Kodu | Uygulama Kodu | LookupMulti | Hayır | hedef liste=Uygulama Portföyü, gösterilen alan=UK Kodu&Adı |
| 36 | `KMB_x0020_Stratejiklik_x0020_Dur0` | KMB Stratejiklik Dur0 | Portföy | Choice | Hayır | mode=Dropdown Seçenekler: (1) Yasal Zorunluluk; (1) Teknik Zorunluluk; (2) Stratejik; (2) Süreç İyileştirme ve Geliştirme; (3) Finansal; (3) İş Birimi; (5) Geliştirme; Dış Proje |
| 37 | `KMB_x0020__x00d6_ncelik_x0020_S_` | KMB Öncelik S_ | KMB Öncelik Sırası | Number | Hayır |  |
| 38 | `Kapsam` | Kapsam | Kapsam | Note | Hayır |  |
| 39 | `Kapasite_x0020_Kodu` | Kapasite Kodu | Talep Kapasite Kodu | Choice | Hayır | mode=Dropdown Seçenekler: 0; 1; 2; 3; 4; 5; 6; 7; 8; 9 |
| 40 | `Master_x0020_Plan_x0020_Y_x0131_` | Master Plan Yı | Master Plan Yılı | Choice | Hayır | mode=Dropdown Seçenekler: 0000; 2013; 2014; 2015; 2016; 2017; 2018; 2019; 2020; 2021; 2022; 2023; 2024; 2025; 2026; 2027 |
| 41 | `_x0032_018_x0020_Aday` | 2018 Aday | Gel. Dönem Aday | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 42 | `KMB_x0020_Kodu_x0020__x0028_MP20` | KMB Kodu (MP20 | KMB Kodu (MP2018) | Calculated | Hayır | formula==IF(KMB Talep Durumu<>"Birleştirildi",Title&" ("&KMB Talep Durumu&": "&KMB Talep Adı&")","") (sonuç: Text) |
| 43 | `Program` | Program | Program | Choice | Hayır | mode=Dropdown Seçenekler: Tekil Proje; Bireysel Dijital Dönüşüm; Şube Dijital Dönüşüm; Ticari Dijital Dönüşüm; Dijital Dönüşüm Programı; Karınca Temel Bankacılık Programı; Karınca Ödemeler Programı; Karınca Önyüz Konsolidasyonu ve Orta Katmanın İyileştirilmesi Programı; Karınca Veri Altyapısı Dönüşüm Programı; KRİPTON; Yeni Kart Programı (AKİL); İDDY / IFRS 9 Programı; Atlas Programı; Yapay Zeka; Merkezi Operasyon Dönüşüm; Geleceğin Dijital Müşteri Deneyimi; Ödeme Sistemlerinde Dönüşüm; Tarımda Dönüşüm; Sürdürülebilirlik; Kurum İçi Girişimcilik; Yeni Nesil Çalışma Modeli ve Çalışan Deneyimi; NYDO ve Kurumsal Ödemeler; Bireysel Pazarlama Çevik Alanı; Ticari Bankacılık Deneyim Çevik Alanı; KOBİ ve İşletme Çevik Alanı; Çevik Otomasyon Alanı; Dijital Bankacılık Deneyim Çevik Alanı; Çevik; Bireysel Bankacılık Ürün Alanı; Bireysel Krediler Deneyim Çevik Alanı; Banka Performansının Artırılması; Ödeme Sistemlerinde Liderlik; Tarım, Finans ve Teknolojinin Birlikte Etkin Kullanılması; Çalışanlarımız Geleceğinin Tasarlanması; İştirak Yönetimi; Geleceğin Bankacılığının ve Müşteri Deneyiminin Tasarlanması; Bankamız Finansal Performansının Geliştirilmesi; Ödeme Sistemlerinde Sürdürülebilir Kârlı Büyüme; Çalışanlarımızın Deneyiminin İyileştirilmesi ve Geleceğin Çalışma Modellerinin Oluşturulması; Sürdürülebilirlik Taahhüt ve Politikalarımızın İş Yapış Biçimlerimize Entegre Edilmesi; İştirak Portföyümüzün Etkin Yönetimi; Banka Performansını Artırmaya Yönelik Hedefler; Geleceğin Bankasının, Geleceğin Müşteri Deneyimin ...(kesildi) |
| 44 | `MP_x0020_Ba_x015f_lang_x0131__x0` | MP Başlangı_x0 | Garden Başlangıç Taahhüt | DateTime | Hayır | format=DateOnly |
| 45 | `MP_x0020_Biti_x015f__x0020_Taahh` | MP Bitiş Taahh | Garden Bitiş Taahhüt | DateTime | Hayır | format=DateOnly |
| 46 | `MP_x0020_Ba_x015f_lang_x0131__x00` | MP Başlangı_x00 | MP Başlangıç Taahhüt | DateTime | Hayır | format=DateOnly |
| 47 | `KMB_x0020_Talep_x0020_Tipi_x0020` | KMB Talep Tipi_x0020 | KMB Talep Tipi (CT) | Calculated | Hayır | formula==KMB Talep Durumu (sonuç: Text) |
| 48 | `Ana_x0020_Talep` | Ana Talep | Ana Talep (CT) | Calculated | Hayır | formula==IF(KMB Talep Durumu="Ana Talep",Title&" ("&KMB Talep Durumu&": "&KMB Talep Adı&")","") (sonuç: Text) |
| 49 | `_x0032_018_x0020_MP_x0020_Dahil_` | 2018 MP Dahil_ | 2020 Banka MP Dahil Mi? | Calculated | Hayır | formula==IF(AND(OR(Portföy (BL_x0="",Portföy (BL_x0="(2) Süreç İyileştirme ve Geliştirme",Portföy (BL_x0="(1) Yasal Zorunluluk",Portföy (BL_x0="(1) Teknik Zorunluluk",Portföy (BL_x0="(2) Stratejik",Portföy (BL_x0="(3) Finansal",Portföy (BL_x0="(3) İş Birimi"),Proje Durumu (<>"Askıda",Proje Durumu (<>"İptal",Master Plan Yı0="2026"),"Evet","Hayır") (sonuç: Text) |
| 50 | `Taahh_x00fc_t_x0020_Edilen_x0020` | Taahhüt Edilen_x0020 | Taahhüt Edilen Bitiş Ayı | Calculated | Hayır | formula==IF(MP Bitiş Taahh0<>"",IF(AND(Proje Durumu (="Tamamlandı",Bitiş (Plan_x0<MP Bitiş Taahh),TEXT(Bitiş (Plan_x0,"yyyy")&TEXT(Bitiş (Plan_x0,"mm"),TEXT(MP Bitiş Taahh0,"yyyy")&TEXT(MP Bitiş Taahh0,"mm")),IF(AND(ISBLANK(MP Bitiş Taahh0),Bitiş (Plan_x0<>""),TEXT(Bitiş (Plan_x0,"yyyy")&TEXT(Bitiş (Plan_x0,"mm"),"190001")) (sonuç: Text) |
| 51 | `G_x00fc_ncel_x0020_Planlanan_x00` | Güncel Planlanan_x00 | Güncel Planlanan Bitiş Ayı | Calculated | Hayır | formula==IF(Bitiş (Plan_x0<>"",TEXT(Bitiş (Plan_x0,"yyyy")&TEXT(Bitiş (Plan_x0,"mm"),"190001") (sonuç: Text) |
| 52 | `_x0032_018_x0027_de_x0020_tamaml` | 2018'de tamaml | 2020'de tamamlanacak mı? (Taahhüt) | Calculated | Hayır | formula==IF(AND(2019 Tüm_x0020="Evet",Taahhüt Edilen_x0020<"202701",Taahhüt Edilen_x0020>"190001"),"Evet","Hayır") (sonuç: Text) |
| 53 | `_x015e_ubat_x0020_hedefinde_x002` | Şubat hedefinde_x002 | Rapor Ayı Protokol Hedefinde Var mı? | Calculated | Hayır | formula==IF(AND(2018'de tamaml="Evet",Taahhüt Edilen_x0020<"202009",Taahhüt Edilen_x0020>"190001"),"Evet","Hayır") (sonuç: Text) |
| 54 | `Tamamland_x0131__x0020_m_x0131__` | Tamamlandı mı_ | Tamamlandı mı? | Calculated | Hayır | formula==IF(AND(Proje Durumu (="Tamamlandı",2019 Tüm_x0020="Evet"),"Evet","Hayır") (sonuç: Text) |
| 55 | `Gecikenlere_x0020_Dahil_x0020_Mi` | Gecikenlere Dahil Mi | Gecikenlere Dahil Mi? | Calculated | Hayır | formula==IF(AND(2019 Tüm_x0020="Evet",Şubat hedefinde_x002="Evet",Tamamlandı mı_="Hayır"),"Evet","Hayır") (sonuç: Text) |
| 56 | `Proje_x0020_Kodu_x0020__x0028_W_` | Proje Kodu (W_ | Proje Kodu (WT) | Text | Hayır | max=255 |
| 57 | `Proje_x0020_Durumu_x0020__x0028_` | Proje Durumu ( | Proje Durumu (WT) | Text | Hayır | max=255 |
| 58 | `Proje_x0020_Y_x00f6_neticisi_x00` | Proje Yöneticisi_x00 | Proje Yöneticisi (WT) | Text | Hayır | max=255 |
| 59 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x` | Yürürlükteki_x | Yürürlükteki Protokol (WT) | Text | Hayır | max=255 |
| 60 | `Biti_x015f__x0020__x0028_Plan_x0` | Bitiş (Plan_x0 | Bitiş (Plan/Gerçek) (WD) | DateTime | Hayır | format=DateOnly |
| 61 | `MP_x0020_Biti_x015f__x0020_Taahh0` | MP Bitiş Taahh0 | MP Bitiş Taahhüt (WD) | DateTime | Hayır | format=DateOnly |
| 62 | `Talep_x0020_Kapasite_x0020_Kodu_` | Talep Kapasite Kodu_ | Talep Kapasite Kodu (BL) | Text | Hayır | max=255 |
| 63 | `Master_x0020_Plan_x0020_Y_x0131_0` | Master Plan Yı0 | Master Plan Yılı (BL) | Text | Hayır | max=255 |
| 64 | `Program_x0020__x0028_BL_x0029_` | Program (BL) | Program (BL) | Text | Hayır | max=255 |
| 65 | `Portf_x00f6_y_x0020__x0028_BL_x0` | Portföy (BL_x0 | Portföy (BL) | Text | Hayır | max=255 |
| 66 | `Talepten_x0020_Sorumlu_x0020_Dir3` | Talepten Sorumlu Dir3 | Talepten Sorumlu Direktörlük (WT) | Text | Hayır | max=255 |
| 67 | `Talepten_x0020_Sorumlu_x0020_Dir4` | Talepten Sorumlu Dir4 | Talepten Sorumlu Dir. E-Posta (WT) | Text | Hayır | max=255 |
| 68 | `Talepten_x0020_Sorumlu_x0020_Dir5` | Talepten Sorumlu Dir5 | Talepten Sorumlu Direktör (WT) | Text | Hayır | max=255 |
| 69 | `Talep_x0020_Ge_x00e7_erlilik_x00` | Talep Geçerlilik_x00 | Talep Geçerlilik Durumu | Choice | Hayır | mode=RadioButtons Seçenekler: Aktif; Pasif |
| 70 | `Master_x0020_Plan_x0020_Y_x0131_1` | Master Plan Yı1 | Master Plan Yılı (WF) | Calculated | Hayır | formula==Master Plan Yı (sonuç: Text) |
| 71 | `Talep_x0020_Kodu_x0020__x0026__x` | Talep Kodu &_x | Talep Kodu & Adı | Calculated | Hayır | formula==Title&" - "&LEFT(KMB Talep Adı,65) (sonuç: Text) |
| 72 | `WorkflowName` | WorkflowName | Workflow Name | Text | Hayır |  |
| 73 | `_x0032_019_x0020_T_x00fc_m_x0020` | 2019 Tüm_x0020 | 2020 Tüm MP dahil mi? | Calculated | Hayır | formula==IF(AND(Proje Durumu (<>"Askıda",Proje Durumu (<>"İptal",Master Plan Yı0="2026"),"Evet","Hayır") (sonuç: Text) |
| 74 | `Donan_x0131_m_x0020_A_x00e7__x01` | Donanım Aç_x01 | Donanım Açıklama | Note | Hayır |  |
| 75 | `_x00dc_r_x00fc_n_x0020_Kodu_x002` | Ürün Kodu_x002 | Ürün Kodu&Adı (WT) | Text | Hayır | max=255 |
| 76 | `Birle_x015f_tirilen_x0020_Talepl` | Birleştirilen Talepl | Birleştirilen Talepler | Calculated | Hayır | formula==KMB Talep Durumu="Birleştirildi" (sonuç: Text) |
| 77 | `Birle_x015f_tirilmi_x015f__x0020` | Birleştirilmiş_x0020 | Birleştirilmiş Talepler | Calculated | Hayır | formula==IF(KMB Talep Durumu="Birleştirildi",Talep Kodu &_x,"") (sonuç: Text) |
| 78 | `Planlanan_x0020_Talep_x0020_Dene` | Planlanan Talep Dene | Planlanan Talep Deneyim Tribe'da mı Yapılacak? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 79 | `Talep_x0020_Sahibi_x0020_B_x00f6` | Talep Sahibi B_x00f6 | Talep Sahibi Bölüm (WT) | Text | Hayır | max=255 |
| 80 | `PaydasDirektorlukler_x0028_WT_x0` | PaydasDirektorlukler(WT_x0 | PaydasDirektorlukler(WT) | Text | Hayır | max=255 |
| 81 | `PaydasDirektorluklerOld_x0028_WT` | PaydasDirektorluklerOld(WT | PaydasDirektorluklerOld(WT) | Text | Hayır | max=255 |
| 82 | `Ana_x0020_Talep_x0020_Proje_x002` | Ana Talep Proje_x002 | Ana Talep Proje Kodu (LWT) | Text | Hayır | max=255 |
| 83 | `MP_x0020_Kapan_x0131__x015f__x00` | MP Kapanış_x00 | MP Kapanış Gündeminde Değerlendirilmeli | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır; Bilgi Verilecek; Destek İhtiyacı Var; Açık Konu; 3000 Üzeri Efor |
| 84 | `Garden_x0020_Sonras_x0131__x0020` | Garden Sonrası_x0020 | Garden Sonrası Takip Edilecek mi? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 85 | `Talep_x0020_Planlama_x0020_Durum0` | Talep Planlama Durum0 | Talep Planlama Durumu (WT) | Text | Hayır | max=255 |
| 86 | `Proje_x0020_Ad_x0131__x0020__x00` | Proje Adı _x00 | Proje Adı (WT) | Text | Hayır | max=255 |
| 87 | `Talep_x0020_Bu_x0020_Hali_x0020_` | Talep Bu Hali  | Talep Bu Hali ile Planlanabilir mi? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayir |
| 88 | `Payda_x015f__x0020__x0130__x00e7` | Paydaş İ_x00e7 | Paydaş İçin Açıklama(Old) | Note | Hayır |  |
| 89 | `PBI_x0020_Planlama_x0020_Durumu` | PBI Planlama Durumu | PBI Planlama Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Planlandı; Kısmi Planlandı; Planlanmadı |
| 90 | `_x00d6_zellikle_x0020_Planlanmas` | Özellikle Planlanmas | Özellikle Planlanması İsteniyor | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 91 | `Aktif_x0020_Talep` | Aktif Talep | Aktif Talep | Calculated | Hayır | formula==LEFT(IF(OR(Master Plan Yı0>="2020",2018 Aday="Evet"),Talep Kodu &_x,""),100) (sonuç: Text) |
| 92 | `Talep_x0020_Planlama_x0020_Durum1` | Talep Planlama Durum1 | Talep Planlama Durumu (old) | Text | Hayır | max=255 |
| 93 | `Gel_x002e_DonemAdayTalepler` | Gel.DonemAdayTalepler | Gel.DonemAdayTalepler | Calculated | Hayır | formula==IF(2018 Aday="Hayır","",KMB Kodu (MP20) (sonuç: Text) |
| 94 | `Fizibilite` | Fizibilite | Fizibilite | Number | Hayır |  |
| 95 | `Talep_x0020_gelecek_x0020_y_x013` | Talep gelecek y_x013 | Talep gelecek yıl devam edecek mi? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 96 | `Ba_x011f_lant_x0131_l_x0131__x00` | Bağlantılı_x00 | Bağlantılı Talepler | Calculated | Hayır | formula==IF(OR(Master Plan Yı0="2024",2018 Aday="Evet"),Talep Kodu &_x,"") (sonuç: Text) |
| 97 | `NewColumn1` | NewColumn1 | Kapsam Tipi | Choice | Hayır | mode=Dropdown Seçenekler: MP Tekil Talep; MP Backlog - Teknik; MP Backlog - Diğer; MP Backlog - Yasal/Teknik |
| 98 | `MP_x0020_Eforlama_x0020_Kapsam_x` | MP Eforlama Kapsam_x | MP Eforlama Kapsamında mı? | Boolean | Hayır |  |
| 99 | `Plateau_x0020_Ba_x011f__x0131_ml0` | Plateau Bağıml0 | Plateau Bağımlılık Açıklama | Note | Hayır |  |
| 100 | `MP_x0020_Eforlama_x0020_Kapsam_x0` | MP Eforlama Kapsam_x0 | MP Eforlama Kapsamında mı? (WT) | Text | Hayır | max=255 |
| 101 | `Teslimat_x0020_A_x00e7__x0131_la` | Teslimat Açıla | Paydaş Teslimat Açmalı mı? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 102 | `G_x00fc_ndemde_x0020_Konu_x015f_` | Gündemde Konuş | Gündemde Konuşuldu mu? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 103 | `Proje_x0020_Program_x0020_Ad_x01` | Proje Program Ad_x01 | Proje Program Adı (WT) | Text | Hayır | max=255 |
| 104 | `Kapsam_x0020_Tipi_x0020__x0028_W` | Kapsam Tipi (W | Kapsam Tipi (WT) | Text | Hayır | max=255 |
| 105 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 106 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 107 | `LinkTitleNoMenu` | LinkTitleNoMenu | Talep Kodu | Computed | Hayır |  |
| 108 | `LinkTitle` | LinkTitle | Talep Kodu | Computed | Hayır |  |
| 109 | `LinkTitle2` | LinkTitle2 | Talep Kodu | Computed | Hayır | Gizli |
| 110 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 111 | `Ana_x0020_Uygulama_x0020_Kodu_x0` | Ana Uygulama Kodu_x0 | Uygulama Adı | LookupMulti | Hayır | hedef liste=Uygulama Portföyü, gösterilen alan=Uygulama Adı |
| 112 | `Proje_x0020_Kodu_x003a_Kar_x0131` | Proje Kodu:Kar_x0131 | Karınca Inıtiative ID | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Karınca Inıtia |
| 113 | `Proje_x0020_Kodu_x003a_Kar_x01310` | Proje Kodu:Kar_x01310 | Karınca Cluster | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Karınca Cluster |
| 114 | `Proje_x0020_Kodu_x003a_Proje_x00` | Proje Kodu:Proje_x00 | Proje Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 115 | `Proje_x0020_Kodu_x003a_Ba_x015f_` | Proje Kodu:Baş | Başlangıç (Plan) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=MP Baseline Ba_x015f |
| 116 | `Proje_x0020_Kodu_x003a_Biti_x015` | Proje Kodu:Biti_x015 | Bitiş (Plan/Gerçek) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=MP Baseline Biti_x01 |
| 117 | `Proje_x0020_Kodu_x003a_Proje_x000` | Proje Kodu:Proje_x000 | Proje Yöneticisi | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 118 | `Proje_x0020_Kodu_x003a_M_x00fc__` | Proje Kodu:Mü_ | Müşteri | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Müşteri |
| 119 | `Proje_x0020_Kodu_x003a_Durum_x00` | Proje Kodu:Durum_x00 | Proje Durumu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 120 | `Proje_x0020_Kodu_x003a__x00d6_ng` | Proje Kodu:Öng | Proje: Öngörülen Softtech Efor | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Öngörülen_x002 |
| 121 | `Talepten_x0020_Sorumlu_x0020_Dir` | Talepten Sorumlu Dir | Talepten Sorumlu GMY | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=GMY (T) |
| 122 | `Talepten_x0020_Sorumlu_x0020_Dir0` | Talepten Sorumlu Dir0 | Talep Sorumlusu | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=SoftTech/BT |
| 123 | `Proje_x0020_Kodu_x003a_Product_x` | Proje Kodu:Product_x | Product Owner | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Product Owner |
| 124 | `Proje_x0020_Kodu_x003a_Ba_x015f_0` | Proje Kodu:Baş0 | Başlangıç (Protokol) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Başlangıç_x0020 |
| 125 | `Proje_x0020_Kodu_x003a_Biti_x0150` | Proje Kodu:Biti_x0150 | Bitiş (Protokol) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Bitiş Tarihi _ |
| 126 | `Ba_x011f_l_x0131__x0020_Oldu_x010` | Bağlı Oldu_x010 | Ana Talep Kodu (L) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 127 | `Talep_x0020_Efor_x0020_Say_x0131` | Talep Efor Say_x0131 | Talep Efor Sayısı (L) | Lookup | Hayır | hedef liste=Talep Planlanan Efor, gösterilen alan=KMB Talebi0 |
| 128 | `Talepten_x0020_Sorumlu_x0020_Dir1` | Talepten Sorumlu Dir1 | Talepten Sorumlu Dir. E-Posta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=E-posta |
| 129 | `Talepten_x0020_Sorumlu_x0020_Dir2` | Talepten Sorumlu Dir2 | Talepten Sorumlu Direktör | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktör/Birim_x00200 |
| 130 | `Proje_x0020_Kodu_x003a_Protokol_` | Proje Kodu:Protokol_ | Protokol Toplam Efor | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Protokol Toplam Efor |
| 131 | `Proje_x0020_Kodu_x003a__x00d6_ng0` | Proje Kodu:Öng0 | Proje: Öngörülen Bitiş | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Öngörülen_x0021 |
| 132 | `Talepten_x0020_Sorumlu_x0020_Dir6` | Talepten Sorumlu Dir6 | Talepten Sorumlu Direktörlük:Yetkinlik Hattı Lideri (WT) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Portföy Yöneti |
| 133 | `Talebin_x0020_Payda_x015f__x00200` | Talebin Paydaş_x00200 | Talebin Paydaş Direktörlükleri:E-Posta | LookupMulti | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=E-posta |
| 134 | `Talebin_x0020_Payda_x015f__x00201` | Talebin Paydaş_x00201 | Talebin Paydaş Direktörlükleri:Direktörlük Yetkinlik Hat ePosta | LookupMulti | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktörlük Ye |
| 135 | `Talepten_x0020_Sorumlu_x0020_Dir7` | Talepten Sorumlu Dir7 | Talepten Sorumlu Direktörlük:Direktörlük Yetkinlik Hat ePosta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktörlük Ye |
| 136 | `Proje_x0020_Kodu_x003a_YHL_x0028` | Proje Kodu:YHL_x0028 | Proje Kodu:YHL(WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=YHL(WT) |
| 137 | `Ana_x0020_Talep_x003a_Proje_x002` | Ana Talep:Proje_x002 | Ana Talep:Proje Kodu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Kodu (W_ |
| 138 | `Ana_x0020_Talep_x003a_Proje_x0020` | Ana Talep:Proje_x0020 | Ana Talep:Proje Durumu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Durumu ( |
| 139 | `Ana_x0020_Talep_x003a_Proje_x0021` | Ana Talep:Proje_x0021 | Ana Talep:Proje Yöneticisi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Yöneticisi_x00 |
| 140 | `Ana_x0020_Talep_x003a_Y_x00fc_r_` | Ana Talep:Yür_ | Ana Talep:Yürürlükteki Protokol (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Yürürlükteki_x |
| 141 | `Ana_x0020_Talep_x003a_Biti_x015f` | Ana Talep:Biti_x015f | Ana Talep:Bitiş (Plan/Gerçek) (WD) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Bitiş (Plan_x0 |
| 142 | `Ana_x0020_Talep_x003a_MP_x0020_B` | Ana Talep:MP B | Ana Talep:MP Bitiş Taahhüt (WD) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=MP Bitiş Taahh0 |
| 143 | `Program_x0020_Ad_x0131__x003a_Pr` | Program Adı:Pr | Program Adı:Program Adı | Lookup | Hayır | hedef liste=Program, gösterilen alan=Title |
| 144 | `Program_x0020_Ad_x0131__x003a_Pr0` | Program Adı:Pr0 | Program Adı:Program Kodu | Lookup | Hayır | hedef liste=Program, gösterilen alan=Program Kodu |
| 145 | `Talepten_x0020_Sorumlu_x0020_Dir8` | Talepten Sorumlu Dir8 | Talepten Sorumlu Direktörlük:Facilitatorler ePosta (WT) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Facilitatorler ePosta_x002 |
| 146 | `BT_x0020_Strateji_x0020_Grubu_x0` | BT Strateji Grubu_x0 | BT Strateji Grubu (RGT) | Choice | Hayır | mode=Dropdown Seçenekler: Run; Grow; Transform |
| 147 | `paydasdegistimi` | paydasdegistimi | paydasdegistimi | Calculated | Hayır | formula==PaydasDirektorlukler(WT_x0<>PaydasDirektorluklerOld(WT (sonuç: Boolean) |
| 148 | `Jira_x0020_Link` | Jira Link | Jira Link | URL | Hayır | format=Hyperlink |
| 149 | `Ana_x0020_Talep_x003a_Master_x00` | Ana Talep:Master_x00 | Ana Talep:Master Plan Yılı (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı0 |
| 150 | `Ana_x0020_Talep_x003a_Master_x000` | Ana Talep:Master_x000 | Ana Talep:Master Plan Yılı (WF) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı1 |
| 151 | `Ana_x0020_Sorumlu_x0020_Tak_x013` | Ana Sorumlu Tak_x013 | Ana Sorumlu Takım | Lookup | Hayır | hedef liste=Takım Listesi, gösterilen alan=Departman |
| 152 | `Payda_x015f__x0020_Tak_x0131_mla` | Paydaş Takımla | Paydaş Takımlar | LookupMulti | Hayır | hedef liste=Takım Listesi, gösterilen alan=Departman |
| 153 | `Aday_x0020_Y_x0131_l_x0131_` | Aday Yılı | Aday Yılı | MultiChoice | Hayır | mode=Multi Seçenekler: 2026; 2027 |
| 154 | `PaydasDirektorlukler_x0028_WT_x00` | PaydasDirektorlukler(WT_x00 | PaydasDirektorlukler(WT)2 | Note | Hayır |  |
| 155 | `ID` | ID | ID | Counter | Hayır |  |
| 156 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 157 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 158 | `Created` | Created | Created | DateTime | Hayır |  |
| 159 | `Author` | Author | Created By | User | Hayır |  |
| 160 | `Editor` | Editor | Modified By | User | Hayır |  |
| 161 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 162 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 163 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 164 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 165 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 166 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 167 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 168 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 169 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 170 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 171 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 172 | `Order` | Order | Order | Number | Hayır | Gizli |
| 173 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 174 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 175 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 176 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 177 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 178 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 179 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 180 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 181 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 182 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 183 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 184 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 185 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 186 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 187 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 188 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 189 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 190 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 191 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 192 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 193 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 194 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 195 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 196 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 197 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 198 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 199 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 200 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 201 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 202 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 203 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 204 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 205 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 206 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Talebin Olgunluk Seviyesi` (Choice, Dropdown):
  - 0
  - 1
  - 2
  - 3
  - 4
  - 5
- `Talep Tipi` (Choice, Dropdown):
  - Ana Talep
  - Birleştirildi
- `Ana Sorumlu Bilgisi Teyit Edildi mi?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Talep Planlama Durumu` (Choice, Dropdown):
  - Planlandı
  - Planlanmadı
- `Planlanamama/Taahhüt Verilememe Sebebi` (Choice, Dropdown):
  - Ana sorumlu kapasite doluluğu
  - Paydaş kapasite doluluğu
  - Ana sorumlu ve paydaş kapasite doluluğu
  - Paydaş taahhüdü alınamadı
  - Talep içeriği net değil
  - Dış firma bagımlılığı
  - Teknik bağımlılık
  - Talepten vazgeçildi
  - Değerlendirme yapılamadı
  - Sahiplik bilgisi netleşemedi
  - Yetkinlik eksikliği
- `Talep Bulgu Türü` (Choice, Dropdown):
  - KD
  - KZ
- `Paydaş Direktörlük` (Choice, RadioButtons):
  - Yok
  - Var
- `Paydaşlar ile Görüşüldü` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Plateau Bağımlılıkları` (MultiChoice, checkbox/multi):
  - Plateau Bağımlılığı Yoktur
  - Sadece Plateau Support İhtiyacı Vardır
  - Önyüz - Plateau Studio
  - Önyüz - Plateau Studio Mobil
  - Önyüz - Plateau Studio (Process)
  - Önyüz - Plateau Superapp
  - Önyüz - Plateau Symphony
  - Önyüz - Plateau Service Designer
  - Platform - Plateau Framework (Java)
  - Platform - Plateau Framework (.Net)
  - Platform - Plateau Framework Services (Parameter, .NET, Symphony, Metadata, Reporting, DYS vb.)
  - Platform - Plateau API Gateway/Edge
  - Platform - Plateau IAM
  - Platform - Plateau Notification
  - Platform - Plateau Rise Framework
  - Plateau Diğer
- `Yetkinlikler` (MultiChoice, checkbox/multi):
  - .Net
  - Agile Development
  - Android
  - Angular JS
  - API  REST
  - COBOL
  - Data Science
  - DB2
  - DevOps (CI/CD)
  - IOS
  - Java
  - Javascript
  - Machine Learning
  - MCM
  - Microservices
  - MSSQL
  - PEGA
  - PL/SQL
  - Python
  - Rally
  - SOA  Service Oriented
  - Spring Boot
  - SQL
  - Test Automation (UI & Service)
  - Vue.js
  - WebMethods
  - Diğer
- `Standart Dışı Donanım/Altyapı İhtiyacı Var mı?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Yüksek Kaynak/Kapasite İhtiyacı Var mı?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Donanım/Altyapı/Kapasite İhtiyacının Olgunluk Seviyesi Nedir?` (Choice, Dropdown):
  - Yüksek
  - Orta
  - Düşük
- `Portföy` (Choice, Dropdown):
  - (1) Yasal Zorunluluk
  - (1) Teknik Zorunluluk
  - (2) Stratejik
  - (2) Süreç İyileştirme ve Geliştirme
  - (3) Finansal
  - (3) İş Birimi
  - (5) Geliştirme
  - Dış Proje
- `Talep Kapasite Kodu` (Choice, Dropdown):
  - 0
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
  - 9
- `Master Plan Yılı` (Choice, Dropdown):
  - 0000
  - 2013
  - 2014
  - 2015
  - 2016
  - 2017
  - 2018
  - 2019
  - 2020
  - 2021
  - 2022
  - 2023
  - 2024
  - 2025
  - 2026
  - 2027
- `Gel. Dönem Aday` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Program` (Choice, Dropdown):
  - Tekil Proje
  - Bireysel Dijital Dönüşüm
  - Şube Dijital Dönüşüm
  - Ticari Dijital Dönüşüm
  - Dijital Dönüşüm Programı
  - Karınca Temel Bankacılık Programı
  - Karınca Ödemeler Programı
  - Karınca Önyüz Konsolidasyonu ve Orta Katmanın İyileştirilmesi Programı
  - Karınca Veri Altyapısı Dönüşüm Programı
  - KRİPTON
  - Yeni Kart Programı (AKİL)
  - İDDY / IFRS 9 Programı
  - Atlas Programı
  - Yapay Zeka
  - Merkezi Operasyon Dönüşüm
  - Geleceğin Dijital Müşteri Deneyimi
  - Ödeme Sistemlerinde Dönüşüm
  - Tarımda Dönüşüm
  - Sürdürülebilirlik
  - Kurum İçi Girişimcilik
  - Yeni Nesil Çalışma Modeli ve Çalışan Deneyimi
  - NYDO ve Kurumsal Ödemeler
  - Bireysel Pazarlama Çevik Alanı
  - Ticari Bankacılık Deneyim Çevik Alanı
  - KOBİ ve İşletme Çevik Alanı
  - Çevik Otomasyon Alanı
  - Dijital Bankacılık Deneyim Çevik Alanı
  - Çevik
  - Bireysel Bankacılık Ürün Alanı
  - Bireysel Krediler Deneyim Çevik Alanı
  - Banka Performansının Artırılması
  - Ödeme Sistemlerinde Liderlik
  - Tarım, Finans ve Teknolojinin Birlikte Etkin Kullanılması
  - Çalışanlarımız Geleceğinin Tasarlanması
  - İştirak Yönetimi
  - Geleceğin Bankacılığının ve Müşteri Deneyiminin Tasarlanması
  - Bankamız Finansal Performansının Geliştirilmesi
  - Ödeme Sistemlerinde Sürdürülebilir Kârlı Büyüme
  - Çalışanlarımızın Deneyiminin İyileştirilmesi ve Geleceğin Çalışma Modellerinin Oluşturulması
  - Sürdürülebilirlik Taahhüt ve Politikalarımızın İş Yapış Biçimlerimize Entegre Edilmesi
  - İştirak Portföyümüzün Etkin Yönetimi
  - Banka Performansını Artırmaya Yönelik Hedefler
  - Geleceğin Bankasının, Geleceğin Müşteri Deneyiminin Tasarlanması
  - Tarım, Finans ve Teknolojinin Birlikte Etkin Kullanımı
  - Çalışanlarımızın Yetkinlik ve Deneyiminin Geliştirilmesi
  - Süreç İyileştirme ve Geliştirme
- `Talep Geçerlilik Durumu` (Choice, RadioButtons):
  - Aktif
  - Pasif
- `Planlanan Talep Deneyim Tribe'da mı Yapılacak?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `MP Kapanış Gündeminde Değerlendirilmeli` (Choice, RadioButtons):
  - Evet
  - Hayır
  - Bilgi Verilecek
  - Destek İhtiyacı Var
  - Açık Konu
  - 3000 Üzeri Efor
- `Garden Sonrası Takip Edilecek mi?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Talep Bu Hali ile Planlanabilir mi?` (Choice, RadioButtons):
  - Evet
  - Hayir
- `PBI Planlama Durumu` (Choice, Dropdown):
  - Planlandı
  - Kısmi Planlandı
  - Planlanmadı
- `Özellikle Planlanması İsteniyor` (Choice, Dropdown):
  - Evet
  - Hayır
- `Talep gelecek yıl devam edecek mi?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Kapsam Tipi` (Choice, Dropdown):
  - MP Tekil Talep
  - MP Backlog - Teknik
  - MP Backlog - Diğer
  - MP Backlog - Yasal/Teknik
- `Paydaş Teslimat Açmalı mı?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Gündemde Konuşuldu mu?` (Choice, Dropdown):
  - Evet
  - Hayır
- `BT Strateji Grubu (RGT)` (Choice, Dropdown):
  - Run
  - Grow
  - Transform
- `Aday Yılı` (MultiChoice, checkbox/multi):
  - 2026
  - 2027

---

<a id="liste-13"></a>
## 13. KMK Gündem

- **Entity type:** KMK_x0020_GndemList
- **GUID:** d4056435-0fa0-4e20-811f-267f27b3f23a
- **URL:** http://pys.softtech/kby/Lists/KMK Gndem
- **Kayıt sayısı:** 1704
- **Alan sayısı:** 85

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Title` | Title | Title | Text | Hayır | max=255 |
| 2 | `Proje_x0020_Kodu_x0026_Ad_x0131_` | Proje Kodu&Adı | Proje Kodu&Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Kodu&Adı |
| 3 | `KMK_x0027_ya_x0020_Geli_x015f__x` | KMK'ya Geliş_x | KMK'ya Geliş Sebebi | Choice | Hayır | mode=Dropdown Seçenekler: Proje Açılışı; Kapsam/Mimari/Tarih/Bütçe Değişikliği; Proje Kapanışı; Proje/Teslimat Askıya Alma; MP Yılı Dışına Teslimat Öteleme (Agile Proje); Toplam Proje Eforu Değişmeden Talep Bütçe Değişikliği |
| 4 | `Yeni_x0020_Haz_x0131_rlanan_x002` | Yeni Hazırlanan_x002 | Yeni Hazırlanan Protokol | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Title |
| 5 | `KMK_x0020_G_x00fc_ndemini_x0020_` | KMK Gündemini  | KMK Gündemini Getiren | Lookup | Evet | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 6 | `KMK_x0027_ya_x0020_Geli_x015f__x0` | KMK'ya Geliş_x0 | KMK'ya Geliş Açıklaması | Note | Hayır |  |
| 7 | `Toplant_x0131__x0020_Kat_x0131_l` | Toplantı Katıl | Toplantı Katılımcıları | Note | Hayır |  |
| 8 | `KMK_x0020_Tarihi` | KMK Tarihi | KMK Tarihi | DateTime | Evet | format=DateOnly |
| 9 | `G_x00fc_ndem_x0020_Stat_x00fc_s_` | Gündem Statüs_ | Gündem Statüsü | Choice | Hayır | mode=Dropdown Seçenekler: Yeni(PY); PKR Kontrol(PYS); PKR Hatası(PY); Yetkili Değerlendirmesinde(YHL); Gündeme Eklenebilir(PPY); KMB Değerlendirmesinde(KMB); Onaylandı; Güncelleme Gerekiyor(PY); Reddedildi; İptal |
| 10 | `KMB_x0020_De_x011f_erlendirmesi` | KMB Değerlendirmesi | KMB Değerlendirmesi | Note | Hayır |  |
| 11 | `Dengeli_x0020_Teslimat_x0020_Da_` | Dengeli Teslimat Da_ | Dengeli Teslimat Dağılım Durum Açıklaması | Note | Evet |  |
| 12 | `BildirimGittimi` | BildirimGittimi | OncekiStatu | Text | Hayır | max=255 |
| 13 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 14 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 15 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 16 | `Proje_x0020_Kodu_x0026_Ad_x0131_0` | Proje Kodu&Adı0 | Proje Kodu&Adı:Protokol Onay Tarihi (WD) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Protokol Onay Tarihi |
| 17 | `Proje_x0020_Kodu_x0026_Ad_x0131_1` | Proje Kodu&Adı1 | Proje Kodu&Adı:Sözleşme Tarihi (BL) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Sözleşme Tarih0 |
| 18 | `Proje_x0020_Kodu_x0026_Ad_x0131_2` | Proje Kodu&Adı2 | Proje Kodu&Adı:Talep Kodu (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Talep Kodu (WT |
| 19 | `Proje_x0020_Kodu_x0026_Ad_x0131_3` | Proje Kodu&Adı3 | Proje Kodu&Adı:Program (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Program (WT) |
| 20 | `Proje_x0020_Kodu_x0026_Ad_x0131_4` | Proje Kodu&Adı4 | Proje Kodu&Adı:Proje Kodu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Title |
| 21 | `Proje_x0020_Kodu_x0026_Ad_x0131_5` | Proje Kodu&Adı5 | Proje Kodu&Adı:YHL(WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=YHL(WT) |
| 22 | `KMKbildi` | KMKbildi | KMK_bildirimler | WorkflowStatus | Hayır |  |
| 23 | `Proje_x0020_Kodu_x0026_Ad_x0131_6` | Proje Kodu&Adı6 | Proje Kodu&Adı:Yürürlükteki Protokol (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Yürürlükteki_x13 |
| 24 | `Proje_x0020_Kodu_x0026_Ad_x0131_7` | Proje Kodu&Adı7 | Proje Kodu&Adı:Durum (CT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 25 | `Proje_x0020_Kodu_x0026_Ad_x0131_8` | Proje Kodu&Adı8 | Proje Kodu&Adı:Ana Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Sorumlu Direkt_x5 |
| 26 | `PPY_x0020_De_x011f_erlendirmesi` | PPY Değerlendirmesi | PPY Değerlendirmesi | Note | Hayır |  |
| 27 | `YHL_x0020_De_x011f_erlendirmesi` | YHL Değerlendirmesi | YHL Değerlendirmesi | Note | Hayır |  |
| 28 | `Proje_x0020_Kodu_x0026_Ad_x0131_9` | Proje Kodu&Adı9 | Proje Kodu&Adı:Müşteri | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Müşteri |
| 29 | `MP_x0020_B_x00fc_t_x00e7_e_x0020` | MP Bütçe_x0020 | MP Bütçe Güncelleme İhtiyacı | Choice | Hayır | mode=Dropdown Seçenekler: Yok; Var; Tamamlandı |
| 30 | `PKR_x0020_Hata_x0020_Notu` | PKR Hata Notu | PKR Hata Notu | Note | Hayır |  |
| 31 | `ID` | ID | ID | Counter | Hayır |  |
| 32 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 33 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 34 | `Created` | Created | Created | DateTime | Hayır |  |
| 35 | `Author` | Author | Created By | User | Hayır |  |
| 36 | `Editor` | Editor | Modified By | User | Hayır |  |
| 37 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 38 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 39 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 40 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 41 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 42 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 43 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 44 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 45 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 46 | `LinkTitleNoMenu` | LinkTitleNoMenu | Title | Computed | Hayır |  |
| 47 | `LinkTitle` | LinkTitle | Title | Computed | Hayır |  |
| 48 | `LinkTitle2` | LinkTitle2 | Title | Computed | Hayır | Gizli |
| 49 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 50 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 51 | `Order` | Order | Order | Number | Hayır | Gizli |
| 52 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 53 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 54 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 55 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 56 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 57 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 58 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 59 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 60 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 61 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 62 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 63 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 64 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 65 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 66 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 67 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 68 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 69 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 70 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 71 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 72 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 73 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 74 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 75 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 76 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 77 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 78 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 79 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 80 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 81 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 82 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 83 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 84 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 85 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `KMK'ya Geliş Sebebi` (Choice, Dropdown):
  - Proje Açılışı
  - Kapsam/Mimari/Tarih/Bütçe Değişikliği
  - Proje Kapanışı
  - Proje/Teslimat Askıya Alma
  - MP Yılı Dışına Teslimat Öteleme (Agile Proje)
  - Toplam Proje Eforu Değişmeden Talep Bütçe Değişikliği
- `Gündem Statüsü` (Choice, Dropdown):
  - Yeni(PY)
  - PKR Kontrol(PYS)
  - PKR Hatası(PY)
  - Yetkili Değerlendirmesinde(YHL)
  - Gündeme Eklenebilir(PPY)
  - KMB Değerlendirmesinde(KMB)
  - Onaylandı
  - Güncelleme Gerekiyor(PY)
  - Reddedildi
  - İptal
- `MP Bütçe Güncelleme İhtiyacı` (Choice, Dropdown):
  - Yok
  - Var
  - Tamamlandı

---

<a id="liste-14"></a>
## 14. Mimari Gündem

- **Entity type:** Mimari_x0020_GndemList
- **GUID:** 31ccedb6-3ffc-4589-8f64-57fd6724872d
- **URL:** http://pys.softtech/kby/Lists/Mimari Gndem
- **Kayıt sayısı:** 334
- **Alan sayısı:** 78

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Title` | Title | Konu Başlığı | Text | Evet | max=255 |
| 2 | `Konu_x0020_A_x00e7__x0131_klamas` | Konu Açıklamas | Konu Açıklaması | Note | Evet |  |
| 3 | `Toplant_x0131__x0020__x0028__x01` | Toplantı (_x01 | Toplantı (İlk) Geliş Tarihi | DateTime | Evet | format=DateOnly |
| 4 | `Toplant_x0131__x0020__x0028_Tekr` | Toplantı (Tekr | Toplantı (Tekrar) Geliş Tarihi | DateTime | Hayır | format=DateOnly |
| 5 | `Sorumlu_x0020_Direkt_x00f6_rl_x0` | Sorumlu Direktörl_x0 | Sorumlu Direktörlük | Lookup | Evet | hedef liste=Direktörlükler/Birimler, gösterilen alan=Title |
| 6 | `Toplant_x0131_ya_x0020_Geli_x015` | Toplantıya Geli_x015 | Toplantıya Geliş Amacı | Choice | Hayır | mode=RadioButtons Seçenekler: Mimari İstisna (Mimari istisna tanımlatma, değişiklik, iptal talepleri); Teknik Borç (Teknik borç tanımlatma, değişiklik, iptal talepleri); Ürün Proje Açılışı; Ürün Projesinde Mimari Değişiklik Talebi; Ürün Proje Kapanış/To Be Mimari Kontrol; BTMK Konusu; Görüş Alma (Görüş/yönlendirme talep edilen diğer konular) |
| 7 | `_x0130_lgili_x0020_Teknik_x0020_` | İlgili Teknik  | İlgili Teknik Borç/Mimari İstisna | Lookup | Hayır | hedef liste=Teknik Borç ve Mimari İstisnalar, gösterilen alan=ID – Adı |
| 8 | `Toplant_x0131_ya_x0020_Kat_x0131` | Toplantıya Kat_x0131 | Toplantı Katılımcıları | Note | Hayır |  |
| 9 | `Durum` | Durum | Durum | Choice | Evet | mode=RadioButtons Seçenekler: Açık; Kapalı |
| 10 | `Takip_x0020_Sorumlusu` | Takip Sorumlusu | Takip Sorumlusu | Text | Hayır | max=255 |
| 11 | `BTMK_x0027_da_x0020_G_x00f6_r_x0` | BTMK'da Gör_x0 | BTMK'da Görüşülecek mi? | Choice | Hayır | mode=Dropdown Seçenekler: Görüşülecek; Görüşüldü |
| 12 | `PDK_x0027_da_x0020_G_x00f6_r_x00` | PDK'da Gör_x00 | PDK'da Görüşülecek mi? | Choice | Hayır | mode=Dropdown Seçenekler: Görüşülecek; Görüşüldü |
| 13 | `Portf_x00f6_y_x0020_Toplant_x013` | Portföy Toplant_x013 | Portföy Toplantısında Görüşülecek Mi? | Choice | Hayır | mode=Dropdown Seçenekler: Görüşülecek; Görüşüldü |
| 14 | `Toplant_x0131__x0020_Tarih_x00e7` | Toplantı Tarih_x00e7 | Toplantı Tarihçesi/Alınan Karar | Note | Hayır |  |
| 15 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 16 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 17 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 18 | `Sorumlu_x0020_Direkt_x00f6_rl_x00` | Sorumlu Direktörl_x00 | Sorumlu Direktörlük:GMY (T) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=GMY (T) |
| 19 | `Sorumlu_x0020_Direkt_x00f6_rl_x01` | Sorumlu Direktörl_x01 | Sorumlu Direktörlük:Direktör/Birim Müdürü | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktör/Birim_x00200 |
| 20 | `LinkTitleNoMenu` | LinkTitleNoMenu | Konu Başlığı | Computed | Hayır |  |
| 21 | `LinkTitle` | LinkTitle | Konu Başlığı | Computed | Hayır |  |
| 22 | `LinkTitle2` | LinkTitle2 | Konu Başlığı | Computed | Hayır | Gizli |
| 23 | `Author` | Author | Created By | User | Hayır |  |
| 24 | `Editor` | Editor | Modified By | User | Hayır |  |
| 25 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 26 | `Created` | Created | Created | DateTime | Hayır |  |
| 27 | `_x0130_lgili_x0020_Teknik_x0020_0` | İlgili Teknik 0 | İlgili Teknik Borç/Mimari İstisna:Adı | Lookup | Hayır | hedef liste=Teknik Borç ve Mimari İstisnalar, gösterilen alan=Title |
| 28 | `_x0130_lgili_x0020_Teknik_x0020_1` | İlgili Teknik 1 | İlgili Teknik Borç/Mimari İstisna:Kayıt ID | Lookup | Hayır | hedef liste=Teknik Borç ve Mimari İstisnalar, gösterilen alan=Kayıt ID |
| 29 | `_x00dc_r_x00fc_n_x0020_Bilgisi` | Ürün Bilgisi | Ürün Bilgisi | Text | Hayır | max=255 |
| 30 | `_x0130_lgili_x0020_Proje` | İlgili Proje | İlgili Proje | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Proje Kodu&Adı |
| 31 | `ID` | ID | ID | Counter | Hayır |  |
| 32 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 33 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 34 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 35 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 36 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 37 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 38 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 39 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 40 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 41 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 42 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 43 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 44 | `Order` | Order | Order | Number | Hayır | Gizli |
| 45 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 46 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 47 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 48 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 49 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 50 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 51 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 52 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 53 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 54 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 55 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 56 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 57 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 58 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 59 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 60 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 61 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 62 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 63 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 64 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 65 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 66 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 67 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 68 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 69 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 70 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 71 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 72 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 73 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 74 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 75 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 76 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 77 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 78 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Toplantıya Geliş Amacı` (Choice, RadioButtons):
  - Mimari İstisna (Mimari istisna tanımlatma, değişiklik, iptal talepleri)
  - Teknik Borç (Teknik borç tanımlatma, değişiklik, iptal talepleri)
  - Ürün Proje Açılışı
  - Ürün Projesinde Mimari Değişiklik Talebi
  - Ürün Proje Kapanış/To Be Mimari Kontrol
  - BTMK Konusu
  - Görüş Alma (Görüş/yönlendirme talep edilen diğer konular)
- `Durum` (Choice, RadioButtons):
  - Açık
  - Kapalı
- `BTMK'da Görüşülecek mi?` (Choice, Dropdown):
  - Görüşülecek
  - Görüşüldü
- `PDK'da Görüşülecek mi?` (Choice, Dropdown):
  - Görüşülecek
  - Görüşüldü
- `Portföy Toplantısında Görüşülecek Mi?` (Choice, Dropdown):
  - Görüşülecek
  - Görüşüldü

---

<a id="liste-15"></a>
## 15. MP Bütçe

- **Entity type:** MP_x0020_BteList
- **GUID:** 57565755-732a-4467-9a89-b74838b566a2
- **URL:** http://pys.softtech/kby/Lists/MP Bte
- **Kayıt sayısı:** 7156
- **Alan sayısı:** 88

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Title` | Title | Title | Text | Hayır | max=255 |
| 2 | `M_x00fc_d_x00fc_rl_x00fc_k_x0020` | Müdürlük_x0020 | Müdürlük Kodu | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Kod |
| 3 | `Ana_x0020_Talep_x0020_Kodu` | Ana Talep Kodu | Ana Talep Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 4 | `Ba_x011f_lant_x0131_l_x0131__x00` | Bağlantılı_x00 | Bağlantılı Talep Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 5 | `Kaynak_x0020_Tipi` | Kaynak Tipi | Kaynak Tipi | Choice | Hayır | mode=Dropdown Seçenekler: Softtech İç Kaynak; Dış Kaynak (Softtech Sözleşmeli); Dış Kaynak (Banka Sözleşmeli); VYB; Yapay Zeka; BT |
| 6 | `B_x00fc_t_x00e7_e_x0020_Eforu` | Bütçe Eforu | Bütçe Eforu | Number | Hayır |  |
| 7 | `MP_x0020_Y_x0131_l_x0131_` | MP Yılı | MP Yılı | Choice | Hayır | mode=Dropdown Seçenekler: 2022; 2023; 2024; 2025; 2026 |
| 8 | `Not` | Not | Not | Note | Hayır |  |
| 9 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 10 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 11 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 12 | `M_x00fc_d_x00fc_rl_x00fc_k_x00200` | Müdürlük_x00200 | Müdürlüğün Bağlı Olduğu Direktörlük | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Bağlı Oldu_x014 |
| 13 | `Ana_x0020_Talep_x0020_Kodu_x003a` | Ana Talep Kodu_x003a | Ana Talep Proje Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Kodu (W_ |
| 14 | `Ana_x0020_Talep_x0020_Kodu_x003a0` | Ana Talep Kodu_x003a0 | Ana Talepten Sorumlu Direktörlük | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir3 |
| 15 | `M_x00fc_d_x00fc_rl_x00fc_k_x00201` | Müdürlük_x00201 | Müdürlüğün IK Org. Direktörlüğü | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=IK Org. Direkt0 |
| 16 | `Ba_x011f_lant_x0131_l_x0131__x000` | Bağlantılı_x000 | Bağlantılı Talep Kodu:Talepten Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir3 |
| 17 | `Ba_x011f_lant_x0131_l_x0131__x001` | Bağlantılı_x001 | Bağlantılı Talep Kodu:Ana Talep Proje Kodu (LWT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Ana Talep Proje_x002 |
| 18 | `Ana_x0020_Talep_x0020_Kodu_x003a1` | Ana Talep Kodu_x003a1 | Ana Talep Kodu:KMB Talep Tipi (CT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Tipi_x0020 |
| 19 | `Ba_x011f_lant_x0131_l_x0131__x002` | Bağlantılı_x002 | Bağlantılı Talep Kodu:Program (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Program (BL) |
| 20 | `Ba_x011f_lant_x0131_l_x0131__x003` | Bağlantılı_x003 | Bağlantılı Talep Kodu:Portföy (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Portföy (BL_x0 |
| 21 | `Ana_x0020_Talep_x0020_Kodu_x003a2` | Ana Talep Kodu_x003a2 | Ana Talep Kodu:Proje Yöneticisi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Yöneticisi_x00 |
| 22 | `Ba_x011f_lant_x0131_l_x0131__x004` | Bağlantılı_x004 | Bağlantılı Talep Kodu:Talep Planlama Durumu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Planlama Durum0 |
| 23 | `Ba_x011f_lant_x0131_l_x0131__x005` | Bağlantılı_x005 | Bağlantılı Talep Kodu:Talep Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Adı |
| 24 | `Ba_x011f_lant_x0131_l_x0131__x006` | Bağlantılı_x006 | Bağlantılı Talep Kodu:Talep Sahibi Bölüm (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Sahibi B_x00f6 |
| 25 | `M_x00fc_d_x00fc_rl_x00fc_k_x00202` | Müdürlük_x00202 | Müdürlük Kodu:Müdürlük/Takım | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Title |
| 26 | `M_x00fc_d_x00fc_rl_x00fc_k_x00203` | Müdürlük_x00203 | Müdürlük Kodu:Aktif Müdürlük | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Aktif Müdürl_x |
| 27 | `Ana_x0020_Talep_x0020_Kodu_x003a3` | Ana Talep Kodu_x003a3 | Ana Talep Kodu:Gel.DonemAdayTalepler | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Gel.DonemAdayTalepler |
| 28 | `Ana_x0020_Talep_x0020_Kodu_x003a4` | Ana Talep Kodu_x003a4 | Ana Talep Kodu:Yürürlükteki Protokol (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Yürürlükteki_x |
| 29 | `Ba_x011f_lant_x0131_l_x0131__x007` | Bağlantılı_x007 | Bağlantılı Talep Kodu:Gel.DonemAdayTalepler | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Gel.DonemAdayTalepler |
| 30 | `Ana_x0020_Talep_x0020_Kodu_x003a6` | Ana Talep Kodu_x003a6 | Ana Talep Kodu:Ana Talep Proje Kodu (LWT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Ana Talep Proje_x002 |
| 31 | `Ba_x011f_lant_x0131_l_x0131__x008` | Bağlantılı_x008 | Bağlantılı Talep Kodu:Proje Program Adı (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Program Ad_x01 |
| 32 | `Ba_x011f_lant_x0131_l_x0131__x009` | Bağlantılı_x009 | Bağlantılı Talep Kodu:Master Plan Yılı (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı0 |
| 33 | `Ba_x011f_lant_x0131_l_x0131__x0010` | Bağlantılı_x0010 | Bağlantılı Talep Kodu:Kapsam Tipi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Kapsam Tipi (W |
| 34 | `ID` | ID | ID | Counter | Hayır |  |
| 35 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 36 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 37 | `Created` | Created | Created | DateTime | Hayır |  |
| 38 | `Author` | Author | Created By | User | Hayır |  |
| 39 | `Editor` | Editor | Modified By | User | Hayır |  |
| 40 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 41 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 42 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 43 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 44 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 45 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 46 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 47 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 48 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 49 | `LinkTitleNoMenu` | LinkTitleNoMenu | Title | Computed | Hayır |  |
| 50 | `LinkTitle` | LinkTitle | Title | Computed | Hayır |  |
| 51 | `LinkTitle2` | LinkTitle2 | Title | Computed | Hayır | Gizli |
| 52 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 53 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 54 | `Order` | Order | Order | Number | Hayır | Gizli |
| 55 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 56 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 57 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 58 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 59 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 60 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 61 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 62 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 63 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 64 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 65 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 66 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 67 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 68 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 69 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 70 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 71 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 72 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 73 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 74 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 75 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 76 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 77 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 78 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 79 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 80 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 81 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 82 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 83 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 84 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 85 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 86 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 87 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 88 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Kaynak Tipi` (Choice, Dropdown):
  - Softtech İç Kaynak
  - Dış Kaynak (Softtech Sözleşmeli)
  - Dış Kaynak (Banka Sözleşmeli)
  - VYB
  - Yapay Zeka
  - BT
- `MP Yılı` (Choice, Dropdown):
  - 2022
  - 2023
  - 2024
  - 2025
  - 2026

---

<a id="liste-16"></a>
## 16. Müdürlükler

- **Entity type:** Mdrlk2019List
- **GUID:** 577c998c-2075-43dc-9541-f24039f69270
- **URL:** http://pys.softtech/kby/Lists/Mdrlk2019
- **Kayıt sayısı:** 1028
- **Alan sayısı:** 156

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `G_x00fc_ncel` | Güncel | Güncel | Choice | Evet | mode=RadioButtons Seçenekler: Güncel; Eski |
| 2 | `Kod` | Kod | Kod | Text | Evet | max=255 |
| 3 | `Title` | Title | Müdürlük/Takım | Text | Evet | max=255 |
| 4 | `Ekip_x0020_Tipi` | Ekip Tipi | Ekip Tipi | Choice | Hayır | mode=RadioButtons Seçenekler: Deneyim; Platform; Çevik Dışı; İş Bankası |
| 5 | `M_x00fc_d_x00fc_r` | Müdür | Müdür/Üretim Takım Lideri | Text | Hayır | max=255 |
| 6 | `_x00dc_r_x00fc_n_x0020_Y_x00f6_n` | Ürün Yön | Ürün Yöneticisi | Text | Hayır | max=255 |
| 7 | `Ba_x011f_l_x0131__x0020_Oldu_x01` | Bağlı Oldu_x01 | Bağlı Olduğu Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=LinkTitleNoMenu |
| 8 | `Firma` | Firma | Firma | Text | Hayır | max=255 |
| 9 | `Kaynak` | Kaynak | Kaynak | Choice | Hayır | mode=Dropdown Seçenekler: Deneyim; Platform; Banka Çevik Dönüşüm Dışı; Dış Proje; İş Bankası; Banka - Softtech Hizmet Yönetimi; Dış Proje - Softtech Hizmet Yönetimi |
| 10 | `_x004b_02` | K02 | KS01 | Text | Hayır | max=255 |
| 11 | `_x004b_03` | K03 | KS02 | Text | Hayır | max=255 |
| 12 | `_x004b_04` | K04 | KS03 | Text | Hayır | max=255 |
| 13 | `_x004b_05` | K05 | KS04 | Text | Hayır | max=255 |
| 14 | `_x004b_06` | K06 | KS05 | Text | Hayır | max=255 |
| 15 | `_x004b_07` | K07 | KS06 | Text | Hayır | max=255 |
| 16 | `_x004b_08` | K08 | KS07 | Text | Hayır | max=255 |
| 17 | `_x004b_09` | K09 | KS08 | Text | Hayır | max=255 |
| 18 | `_x004b_10` | K10 | KS09 | Text | Hayır | max=255 |
| 19 | `_x004b_11` | K11 | KS10 | Text | Hayır | max=255 |
| 20 | `_x004b_12` | K12 | KS11 | Text | Hayır | max=255 |
| 21 | `_x004b_S13` | KS13 | KS12 | Text | Hayır | max=255 |
| 22 | `_x0032_017_x0020_Planlanan_x0020` | 2017 Planlanan_x0020 | Planlanan Bakım Oranı | Number | Hayır |  |
| 23 | `_x0041_G02` | AG02 | AG01 | Calculated | Hayır | formula==21*K02 (sonuç: Text) |
| 24 | `_x0041_G03` | AG03 | AG02 | Calculated | Hayır | formula==20*K03 (sonuç: Text) |
| 25 | `_x0041_G04` | AG04 | AG03 | Calculated | Hayır | formula==20.5*K04 (sonuç: Text) |
| 26 | `_x0041_G05` | AG05 | AG04 | Calculated | Hayır | formula==21*K05 (sonuç: Text) |
| 27 | `_x0041_G06` | AG06 | AG05 | Calculated | Hayır | formula==15.5*K06 (sonuç: Text) |
| 28 | `_x0041_G07` | AG07 | AG06 | Calculated | Hayır | formula==22*K07 (sonuç: Text) |
| 29 | `_x0041_G08` | AG08 | AG07 | Calculated | Hayır | formula==22*K08 (sonuç: Text) |
| 30 | `_x0041_G09` | AG09 | AG08 | Calculated | Hayır | formula==21*K09 (sonuç: Text) |
| 31 | `_x0041_G10` | AG10 | AG09 | Calculated | Hayır | formula==22*K10 (sonuç: Text) |
| 32 | `_x0041_G11` | AG11 | AG10 | Calculated | Hayır | formula==20.5*K11 (sonuç: Text) |
| 33 | `_x0041_G12` | AG12 | AG11 | Calculated | Hayır | formula==21*K12 (sonuç: Text) |
| 34 | `_x0041_G13` | AG13 | AG12 | Calculated | Hayır | formula==23*KS13 (sonuç: Text) |
| 35 | `Ayl_x0131_k_x0020_Ort_x002e__x00` | Aylık Ort._x00 | Aylık Ort. Çalışan S. | Calculated | Hayır | formula==(K02+K03+K04+K05+K06+K07+K08+K09+K10+K11+K12+KS13)/12 (sonuç: Number) |
| 36 | `_x0032_017_x0020_Toplam_x0020_Ka` | 2017 Toplam Ka | 2023 MP Toplam Kapasite | Calculated | Hayır | formula==AG02+AG03+AG04+AG05+AG06+AG07+AG08+AG09+AG10+AG11+AG12+AG13 (sonuç: Number) |
| 37 | `_x0049_E02` | IE02 | IE01 | Calculated | Hayır | formula==AG02*0.066 (sonuç: Number) |
| 38 | `_x0049_E03` | IE03 | IE02 | Calculated | Hayır | formula==AG03*0.055 (sonuç: Number) |
| 39 | `_x0049_E04` | IE04 | IE03 | Calculated | Hayır | formula==AG04*0.0668 (sonuç: Number) |
| 40 | `_x0049_E05` | IE05 | IE04 | Calculated | Hayır | formula==AG05*0.1221 (sonuç: Number) |
| 41 | `_x0049_E06` | IE06 | IE05 | Calculated | Hayır | formula==AG06*0.1454 (sonuç: Number) |
| 42 | `_x0049_E07` | IE07 | IE06 | Calculated | Hayır | formula==AG07*0.1146 (sonuç: Number) |
| 43 | `_x0049_E08` | IE08 | IE07 | Calculated | Hayır | formula==AG08*0.1858 (sonuç: Number) |
| 44 | `_x0049_E09` | IE09 | IE08 | Calculated | Hayır | formula==AG09*0.1672 (sonuç: Number) |
| 45 | `_x0049_E10` | IE10 | IE09 | Calculated | Hayır | formula==AG10*0.1187 (sonuç: Number) |
| 46 | `_x0049_E11` | IE11 | IE10 | Calculated | Hayır | formula==AG11*0.0916 (sonuç: Number) |
| 47 | `_x0049_E12` | IE12 | IE11 | Calculated | Hayır | formula==AG12*0.0773 (sonuç: Number) |
| 48 | `_x0049_E13` | IE13 | IE12 | Calculated | Hayır | formula==AG13*0.0693 (sonuç: Number) |
| 49 | `_x0042_K02` | BK02 | BK01 | Calculated | Hayır | formula==AG02*2017 Planlanan_x0020 (sonuç: Number) |
| 50 | `_x0042_K03` | BK03 | BK02 | Calculated | Hayır | formula==AG03*2017 Planlanan_x0020 (sonuç: Number) |
| 51 | `_x0042_K04` | BK04 | BK03 | Calculated | Hayır | formula==AG04*2017 Planlanan_x0020 (sonuç: Number) |
| 52 | `_x0042_K05` | BK05 | BK04 | Calculated | Hayır | formula==AG05*2017 Planlanan_x0020 (sonuç: Number) |
| 53 | `_x0042_K06` | BK06 | BK05 | Calculated | Hayır | formula==AG06*2017 Planlanan_x0020 (sonuç: Number) |
| 54 | `_x0042_K07` | BK07 | BK06 | Calculated | Hayır | formula==AG07*2017 Planlanan_x0020 (sonuç: Number) |
| 55 | `_x0042_K08` | BK08 | BK07 | Calculated | Hayır | formula==AG08*2017 Planlanan_x0020 (sonuç: Number) |
| 56 | `_x0042_K09` | BK09 | BK08 | Calculated | Hayır | formula==AG09*2017 Planlanan_x0020 (sonuç: Number) |
| 57 | `_x0042_K10` | BK10 | BK09 | Calculated | Hayır | formula==AG10*2017 Planlanan_x0020 (sonuç: Number) |
| 58 | `_x0042_K11` | BK11 | BK10 | Calculated | Hayır | formula==AG11*2017 Planlanan_x0020 (sonuç: Number) |
| 59 | `_x0042_K12` | BK12 | BK11 | Calculated | Hayır | formula==AG12*2017 Planlanan_x0020 (sonuç: Number) |
| 60 | `_x0042_K13` | BK13 | BK12 | Calculated | Hayır | formula==AG13*2017 Planlanan_x0020 (sonuç: Number) |
| 61 | `_x0032_017_x0020_Planlanan_x00200` | 2017 Planlanan_x00200 | 2023 Planlanan Bakım Toplam | Calculated | Hayır | formula==BK13+BK02+BK03+BK04+BK05+BK06+BK07+BK08+BK09+BK10+BK11+BK12 (sonuç: Number) |
| 62 | `Y_x00f6_netsel_x0020_Ki_x015f_i_` | Yönetsel Kişi_ | Yönetsel Kişi Sayısı | Number | Hayır |  |
| 63 | `M_x00fc_d_x00fc_rl_x00fc_k_x0020` | Müdürlük_x0020 | Müdürlük Kod-Ad | Calculated | Hayır | formula==Kod&" - "&Title (sonuç: Text) |
| 64 | `Efor_x0020_Kod` | Efor Kod | Efor Kodu | Calculated | Hayır | formula==IF(Güncel="Güncel",Kod,IF(Güncel="Eski",Kod&" [E]",Kod)) (sonuç: Text) |
| 65 | `Not` | Not | Kaynak Açıklaması | Note | Hayır |  |
| 66 | `IK_x0020_Org_x002e__x0020_Direkt` | IK Org. Direkt | IK Org. Direktörlüğü | Choice | Hayır | mode=Dropdown Seçenekler: -; Bankasürans ve Süreç Optimizasyon; Bireysel Krediler; Bireysel Krediler ve Bankasürans; Borsa İşlem Sistemleri; Bulut Teknolojileri ve Platform Hizmetleri; Citizen Development; Çok Kanallı Bankacılık; Çevik Atölye; Developer Experience; Dijital Kanallar ve Kurumsal Uygulamalar; Dijital Varlıklar; Dönüşüm; Finans ve İnsan Kaynakları; Hazine; Hizmet Yönetimi; İnovasyon; Kart İhraç; Kart Kabul; Kartlı Ödemeler Deneyim Alanı; Kartlı Ödemeler Platform Alanı; Kartlı Ödemeler Süreç Yönetimi; Kart Süreç Yönetimi; Kart Süreç Uygulamaları; Üye İşyeri Uygulamaları; Kart Uygulamaları; Kredi İzleme ve Takip; Kurumsal Uygulamalar; Kurumsal İş Çözümleri; Mimari Kurumsal Yetkinlik Merkezi; Mobil Uygulamalar; Müşteri ve Dinamik İş Uygulamaları; Müşteri Yönetimi ve Fiyatlama; Ödemeler; Önyüz Atölyesi; Pazarlama ve Kampanya Uygulamaları; Plateau Önyüz ve Süreç Uygulamaları Geliştirme Platformu; Plateau Platform ve Banka Altyapı Uygulamaları; Profesyonel Hizmetler; Sektörel İş Çözümleri; Sermaye Piyasaları; Sermaye Piyasaları Alım Satım Sistemleri; Sermaye Piyasaları İşlem Sonrası Sistemleri; Servis Bankacılığı; Sistem ve DevOps; Strateji ve Ürün Yönetimi; Şube ve Süreç Uygulamaları; Temel Bankacılık Çözümleri; Ticari Krediler; Uluslararası Bankacılık Çözümleri; Ürün ve Hesap Yönetimi; Varlık Yönetimi ve Yurt Dışı İşlemler; Yatırım Bankacılığı Çözümleri; Yeni Nesil Teknolojiler Orta Katman Uygulamaları; Yeni Nesil Teknolojiler Önyüz ve Süreç Uygulamaları; Borsa İşlem Sistemleri; Proje Ve Port ...(kesildi) |
| 67 | `IK_x0020_Org_x002e__x0020_M_x00f` | IK Org. M_x00f | IK Org. Müdürlüğü | Choice | Hayır | mode=Dropdown Seçenekler: -; Alım Satım Sistemleri; Alım Satım ve Risk Kontrol Sistemleri; Analiz ve Proje Yönetimi; Aracı Kurumlar ve Hazine Uygulamaları; Ar-Ge ve İş Ortaklıkları Yönetimi; AWS ve Müşteri Deneyimi; B2B; Banka Framework; Bankacılık Hazine; Bankamatik; Bankasürans; Bildirim Servisleri; Bilgi Teknolojileri Destek; Bireysel İnternet Bankacılığı; Bireysel Krediler; Borsa Backoffice; Borsa İşlem Sistemleri; Capera Back Office; Conversational AI; Çevik Atölye; Çin; Danışman Kaynak Yönetimi; Delivery Hub; Deneyim Tasarımı; Devops Araçları & Platform Yönetimi; Devops Hattı Geliştirme; Dinamik İş Uygulamaları; Dış Ticaret; Dijital Şube Platformu; Dijital Uygulamalar; Dijital Yatırım Kanalları; Dijitalleşme; Doğal Dil Etkileşimi Geliştirme Platformu; Dönüşüm Atölyesi; EDAS; Entegrasyon; ERP; E-Ticaret; Fatura ve DBS; Finansal Kontrol, İstisna ve Teşvik; Finansal Kurum Uygulamaları; Finansal Yönetim ve Raporlama; Fiyatlama; Görünmez Bankacılık Yazılım Geliştirme; Gün Sonu; Havale, Eft ve Maaş; Hizmet Satış Yönetimi; Hukuk ve Sözleşme; İç Denetim ve Kontrol Müdürlüğü; İdari İşler ve Satınalma; İleri Analitik; İnovasyon 1; İnovasyon 2; İnsan Kaynakları; İş Süreçleri Otomasyon; İşCep; İzleme; Kanal Güvenlik Servisleri ve API; Karar Destek Uygulamaları; Kariyer Yönetimi; Kart Dönüşüm; Kart İhraç 1; Kart İhraç 2; Kart Kabul Dönüşüm; Krediler Hesap Yönetimi; Kurum Entegrasyon; Kurumsal Hizmet Otomasyon; Kurumsal İletişim; Kurumsal Uygulamalar; Maxi Pepper; Maximum İşyeri; Maximum Mobil; Maxitech; Mikr ...(kesildi) |
| 68 | `Pasif` | Pasif | AktifMudurlukAdi | Text | Hayır | max=255 |
| 69 | `NullField` | NullField | NullField | Text | Hayır | max=255 |
| 70 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 71 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 72 | `LinkTitleNoMenu` | LinkTitleNoMenu | Müdürlük/Takım | Computed | Hayır |  |
| 73 | `LinkTitle` | LinkTitle | Müdürlük/Takım | Computed | Hayır |  |
| 74 | `LinkTitle2` | LinkTitle2 | Müdürlük/Takım | Computed | Hayır | Gizli |
| 75 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 76 | `Ba_x011f_l_x0131__x0020_Oldu_x011` | Bağlı Oldu_x011 | GMY | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=GMY (T) |
| 77 | `Ba_x011f_l_x0131__x0020_Oldu_x010` | Bağlı Oldu_x010 | Direktörlük: Direktör | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktör/Birim_x00200 |
| 78 | `Sorumlu_x0020_Oldu_x011f_u_x0020` | Sorumlu Olduğu_x0020 | Sorumlu Olduğu Uygulama Sayısı | Lookup | Hayır | hedef liste=Uygulama Portföyü, gösterilen alan=Teknik İlgili 2 |
| 79 | `Talep_x0020_Efor_x0020_Say_x0131` | Talep Efor Say_x0131 | Talep Efor Sayısı | Lookup | Hayır | hedef liste=Talep Planlanan Efor, gösterilen alan=Müdürlük2019 |
| 80 | `Mudurluk` | Mudurluk | Mudurlukler | WorkflowStatus | Hayır |  |
| 81 | `Ba_x011f_l_x0131__x0020_Oldu_x012` | Bağlı Oldu_x012 | Bağlı Olduğu Direktörlük:E-Posta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=E-posta |
| 82 | `Direkt_x00f6_r_x0020_e_x002d_pos` | Direktör e-pos | Direktör e-posta (WT) | Text | Hayır | max=255 |
| 83 | `IK_org_x0020_M_x00fc_d_x00fc_rl_` | IK_org Müdürl_ | IK_org Müdürlük Kodu | Number | Hayır |  |
| 84 | `Ba_x011f_l_x0131__x0020_Oldu_x013` | Bağlı Oldu_x013 | Bağlı Olduğu Direktörlük:Direktörlük Yetkinlik Hat ePosta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktörlük Ye |
| 85 | `Direkt_x00f6_rl_x00fc_k_x0020_Ye` | Direktörlük Ye | Direktörlük Yetkinlik Hat ePosta (WT) | Text | Hayır | max=255 |
| 86 | `Ba_x011f_l_x0131__x0020_Oldu_x014` | Bağlı Oldu_x014 | Bağlı Olduğu Direktörlük (WT) | Text | Hayır | max=255 |
| 87 | `Kaynak_x0020_Tipi` | Kaynak Tipi | Kaynak Tipi | Choice | Hayır | mode=Dropdown Seçenekler: Softtech İç Kaynak; Dış Kaynak (Softtech Sözleşmeli); Dış Kaynak (Banka Sözleşmeli); Softtech Citizen Destek; VYB; Yapay Zeka; BT |
| 88 | `D_x0131__x015f__x0020_Kaynak_x00` | Dış Kaynak_x00 | Dış Kaynak Firma Bilgisi | Lookup | Hayır | hedef liste=Dış Firma, gösterilen alan=Title |
| 89 | `Y_x0131_l` | Yıl | Yıl | Choice | Hayır | mode=Dropdown Seçenekler: 2024; 2025; 2026; 2027 |
| 90 | `Aktif_x0020_M_x00fc_d_x00fc_rl_x` | Aktif Müdürl_x | Aktif Müdürlük | Calculated | Hayır | formula==IF(Güncel="Güncel",Title,"") (sonuç: Text) |
| 91 | `Ayl_x0131_k_x0020_Ort_x002e__x000` | Aylık Ort._x000 | Aylık Ort. Çalışan S. (WT) | Number | Hayır |  |
| 92 | `IK_x0020_Org_x002e__x0020_Direkt0` | IK Org. Direkt0 | IK Org. Direktörlüğü (WT) | Text | Hayır | max=255 |
| 93 | `Kaynak_x0020_Tipi_x0020__x0028_W` | Kaynak Tipi (W | Kaynak Tipi (WT) | Text | Hayır | max=255 |
| 94 | `Aktik_x0020_M_x00fc_d_x00fc_rl_x` | Aktik Müdürl_x | Aktik Müdürlük Kod Ad | Calculated | Hayır | formula==IF(Güncel="Güncel",Kod&"-"&Title,"") (sonuç: Text) |
| 95 | `Kalan_x0020_Kapasite` | Kalan Kapasite | Kalan Kapasite | Number | Hayır |  |
| 96 | `D_x0131__x015f__x0020_Kaynak_x000` | Dış Kaynak_x000 | Dış Kaynak Banka Bölüm Bilgisi | Lookup | Hayır | hedef liste=Bölümler, gösterilen alan=Title |
| 97 | `Ba_x011f_l_x0131__x0020_Oldu_x015` | Bağlı Oldu_x015 | Bağlı Olduğu Direktörlük:İK Direktörlük Adı | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=İK Direktörl_x |
| 98 | `G_x00fc_ncelleme_x0020_Yap_x0131` | Güncelleme Yap_x0131 | Güncelleme Yapıldı | Boolean | Hayır |  |
| 99 | `Ba_x011f_l_x0131__x0020_Oldu_x016` | Bağlı Oldu_x016 | Bağlı Olduğu Direktörlük:Facilitatorler ePosta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Facilitatorler ePosta_x002 |
| 100 | `Ba_x011f_l_x0131__x0020_Oldu_x017` | Bağlı Oldu_x017 | Bağlı Olduğu Direktörlük:Facilitatorler ePosta (WT) | Text | Hayır | max=255 |
| 101 | `IK_Tak_x0131_mKodu` | IK_TakımKodu | TakımAdi | Lookup | Hayır | hedef liste=Takım Listesi, gösterilen alan=Departman |
| 102 | `IK_Tak_x0131_mKodu_x003a_TakimLi` | IK_TakımKodu:TakimLi | TakımKodu:TakimListesiKod | Lookup | Hayır | hedef liste=Takım Listesi, gösterilen alan=Bölüm Id |
| 103 | `M_x00fc_d_x00fc_rl_x00fc_k_x00200` | Müdürlük_x00200 | Müdürlük MP Güncel | Text | Hayır | max=255 |
| 104 | `M_x00fc_d_x00fc_rl_x00fc_k_x00201` | Müdürlük_x00201 | Müdürlük Kod-Ad (WT) | Text | Hayır | max=255 |
| 105 | `ID` | ID | ID | Counter | Hayır |  |
| 106 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 107 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 108 | `Created` | Created | Created | DateTime | Hayır |  |
| 109 | `Author` | Author | Created By | User | Hayır |  |
| 110 | `Editor` | Editor | Modified By | User | Hayır |  |
| 111 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 112 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 113 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 114 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 115 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 116 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 117 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 118 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 119 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 120 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 121 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 122 | `Order` | Order | Order | Number | Hayır | Gizli |
| 123 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 124 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 125 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 126 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 127 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 128 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 129 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 130 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 131 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 132 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 133 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 134 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 135 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 136 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 137 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 138 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 139 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 140 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 141 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 142 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 143 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 144 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 145 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 146 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 147 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 148 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 149 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 150 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 151 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 152 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 153 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 154 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 155 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 156 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Güncel` (Choice, RadioButtons):
  - Güncel
  - Eski
- `Ekip Tipi` (Choice, RadioButtons):
  - Deneyim
  - Platform
  - Çevik Dışı
  - İş Bankası
- `Kaynak` (Choice, Dropdown):
  - Deneyim
  - Platform
  - Banka Çevik Dönüşüm Dışı
  - Dış Proje
  - İş Bankası
  - Banka - Softtech Hizmet Yönetimi
  - Dış Proje - Softtech Hizmet Yönetimi
- `IK Org. Direktörlüğü` (Choice, Dropdown):
  - -
  - Bankasürans ve Süreç Optimizasyon
  - Bireysel Krediler
  - Bireysel Krediler ve Bankasürans
  - Borsa İşlem Sistemleri
  - Bulut Teknolojileri ve Platform Hizmetleri
  - Citizen Development
  - Çok Kanallı Bankacılık
  - Çevik Atölye
  - Developer Experience
  - Dijital Kanallar ve Kurumsal Uygulamalar
  - Dijital Varlıklar
  - Dönüşüm
  - Finans ve İnsan Kaynakları
  - Hazine
  - Hizmet Yönetimi
  - İnovasyon
  - Kart İhraç
  - Kart Kabul
  - Kartlı Ödemeler Deneyim Alanı
  - Kartlı Ödemeler Platform Alanı
  - Kartlı Ödemeler Süreç Yönetimi
  - Kart Süreç Yönetimi
  - Kart Süreç Uygulamaları
  - Üye İşyeri Uygulamaları
  - Kart Uygulamaları
  - Kredi İzleme ve Takip
  - Kurumsal Uygulamalar
  - Kurumsal İş Çözümleri
  - Mimari Kurumsal Yetkinlik Merkezi
  - Mobil Uygulamalar
  - Müşteri ve Dinamik İş Uygulamaları
  - Müşteri Yönetimi ve Fiyatlama
  - Ödemeler
  - Önyüz Atölyesi
  - Pazarlama ve Kampanya Uygulamaları
  - Plateau Önyüz ve Süreç Uygulamaları Geliştirme Platformu
  - Plateau Platform ve Banka Altyapı Uygulamaları
  - Profesyonel Hizmetler
  - Sektörel İş Çözümleri
  - Sermaye Piyasaları
  - Sermaye Piyasaları Alım Satım Sistemleri
  - Sermaye Piyasaları İşlem Sonrası Sistemleri
  - Servis Bankacılığı
  - Sistem ve DevOps
  - Strateji ve Ürün Yönetimi
  - Şube ve Süreç Uygulamaları
  - Temel Bankacılık Çözümleri
  - Ticari Krediler
  - Uluslararası Bankacılık Çözümleri
  - Ürün ve Hesap Yönetimi
  - Varlık Yönetimi ve Yurt Dışı İşlemler
  - Yatırım Bankacılığı Çözümleri
  - Yeni Nesil Teknolojiler Orta Katman Uygulamaları
  - Yeni Nesil Teknolojiler Önyüz ve Süreç Uygulamaları
  - Borsa İşlem Sistemleri
  - Proje Ve Portföy Yönetimi Yetkinlik Merkezi
  - Veri Analitiği ve Yapay Zeka
  - Veri ve Yapay Zeka Uygulamaları
  - Yapay Zeka Yetkinlik Merkezi
  - BT-PYO
  - VAYZB - Analitik Uygulamalar Birimi
  - VAYZB - İş Zekası Birimi
  - VAYZB - Test Yönetimi Birimi
  - VAYZB - Yapay Zeka Yetkinlik Merkezi Birimi
- `IK Org. Müdürlüğü` (Choice, Dropdown):
  - -
  - Alım Satım Sistemleri
  - Alım Satım ve Risk Kontrol Sistemleri
  - Analiz ve Proje Yönetimi
  - Aracı Kurumlar ve Hazine Uygulamaları
  - Ar-Ge ve İş Ortaklıkları Yönetimi
  - AWS ve Müşteri Deneyimi
  - B2B
  - Banka Framework
  - Bankacılık Hazine
  - Bankamatik
  - Bankasürans
  - Bildirim Servisleri
  - Bilgi Teknolojileri Destek
  - Bireysel İnternet Bankacılığı
  - Bireysel Krediler
  - Borsa Backoffice
  - Borsa İşlem Sistemleri
  - Capera Back Office
  - Conversational AI
  - Çevik Atölye
  - Çin
  - Danışman Kaynak Yönetimi
  - Delivery Hub
  - Deneyim Tasarımı
  - Devops Araçları & Platform Yönetimi
  - Devops Hattı Geliştirme
  - Dinamik İş Uygulamaları
  - Dış Ticaret
  - Dijital Şube Platformu
  - Dijital Uygulamalar
  - Dijital Yatırım Kanalları
  - Dijitalleşme
  - Doğal Dil Etkileşimi Geliştirme Platformu
  - Dönüşüm Atölyesi
  - EDAS
  - Entegrasyon
  - ERP
  - E-Ticaret
  - Fatura ve DBS
  - Finansal Kontrol, İstisna ve Teşvik
  - Finansal Kurum Uygulamaları
  - Finansal Yönetim ve Raporlama
  - Fiyatlama
  - Görünmez Bankacılık Yazılım Geliştirme
  - Gün Sonu
  - Havale, Eft ve Maaş
  - Hizmet Satış Yönetimi
  - Hukuk ve Sözleşme
  - İç Denetim ve Kontrol Müdürlüğü
  - İdari İşler ve Satınalma
  - İleri Analitik
  - İnovasyon 1
  - İnovasyon 2
  - İnsan Kaynakları
  - İş Süreçleri Otomasyon
  - İşCep
  - İzleme
  - Kanal Güvenlik Servisleri ve API
  - Karar Destek Uygulamaları
  - Kariyer Yönetimi
  - Kart Dönüşüm
  - Kart İhraç 1
  - Kart İhraç 2
  - Kart Kabul Dönüşüm
  - Krediler Hesap Yönetimi
  - Kurum Entegrasyon
  - Kurumsal Hizmet Otomasyon
  - Kurumsal İletişim
  - Kurumsal Uygulamalar
  - Maxi Pepper
  - Maximum İşyeri
  - Maximum Mobil
  - Maxitech
  - Mikro Ödeme Kanalları
  - Muhasebe
  - Mutabakat Yönetimi
  - Müşteri ve Entegrasyon Uygulamaları
  - Müşteri İlişk. ve Süreç Entegrasyon Proje Yön.
  - Müşteri İlişkileri Yönetimi
  - Müşteri Limit ve Fon Uyum Sistemleri
  - Müşteri Yönetimi
  - Online
  - Operasyon Merkezi Ürünleri
  - Orchestration
  - Ortak Servisler ve Müşteri Uygulamaları
  - Ödemeler Pega
  - Pega COE
  - Plateau Analiz & Çözüm Geliştirme
  - Plateau Framework
  - Plateau Güvenlik
  - Plateau Mobile
  - Plateau UI
  - PMO
  - Portera
  - Proje ve Marketing
  - Rally for Finance 1
  - Rally for Finance 2
  - Rally for Finance 3
  - Referans Veri Yönetimi ve Hisse Backoffice
  - Robotik Süreç Otomasyon
  - Sermaye Piyasaları
  - SGMK ve Türev Ürünler Backoffice
  - Softtech Akademi
  - Süreç ve Sürekli İyileştirme
  - Tahsis, Limit-Risk ve Kefalet Uygulamaları
  - Takas Chargeback
  - Takip
  - Talep, Portföy ve Mimari Yönetimi
  - Tekcep
  - Telefon Bankacılığı
  - Temel Backoffice
  - Teminat
  - Test Otomasyonu
  - Ticari İnternet Bankacılığı
  - Ticari Krediler
  - Ticari Kullandırım
  - Ticari Tahsis Uygulamaları
  - Uygulama Destek
  - Uyum
  - Ücretlendirme Ve Operasyon
  - Üretim Bandı
  - Ürün Satış Yönetimi
  - Ürün Yönetimi
  - Varlık Yönetimi
  - Vergi ve HGS-OGS
  - Veri Analitiği Platformu
  - Veri Analitiği ve Yapay Zeka
  - Yeni Nesil Yazılım Geliştirme Araçları
  - Plateau Güvenlik
  - Plateau Framework
  - Borsa İşlem Sistemleri
- `Kaynak Tipi` (Choice, Dropdown):
  - Softtech İç Kaynak
  - Dış Kaynak (Softtech Sözleşmeli)
  - Dış Kaynak (Banka Sözleşmeli)
  - Softtech Citizen Destek
  - VYB
  - Yapay Zeka
  - BT
- `Yıl` (Choice, Dropdown):
  - 2024
  - 2025
  - 2026
  - 2027

---

<a id="liste-17"></a>
## 17. Portföy Kritik Konular

- **Entity type:** TPY_x0020_Kritik_x0020_KonularList
- **GUID:** 710071e3-75b2-418d-bcb2-39bea6f32423
- **URL:** http://pys.softtech/kby/Lists/TPY Kritik Konular
- **Kayıt sayısı:** 2331
- **Alan sayısı:** 149

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Genel_x0020_Konu` | Genel Konu | Genel Konu | Boolean | Hayır |  |
| 2 | `Sorumlu_x0020_Direkt_x00f6_rl_x0` | Sorumlu Direktörl_x0 | Sorumlu Direktörlük | Lookup | Evet | hedef liste=Direktörlükler/Birimler, gösterilen alan=Title |
| 3 | `Talep_x0020_Kodu_x0026_Ad_x0131_0` | Talep Kodu&Adı0 | Talep Kodu&Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Kodu &_x |
| 4 | `Proje_x0020_Kodu_x0026_Ad_x0131_` | Proje Kodu&Adı | Proje Kodu&Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Kodu&Adı |
| 5 | `_x00dc_r_x00fc_n_x0020_Ad_x0131_` | Ürün Adı | Ürün Adı | Choice | Hayır | mode=Dropdown Seçenekler: mAistro AI; Visualyze; Sofie NLP; Plateau Platform; Agri; B2B Pazaryeri Platformu (Emtia); Digital Onboarding; Faktoring Platform; Chronos; Lokum; Tedarikçi Finansmanı; Portfolio Plateau; Diğer |
| 6 | `Teslimat_x0020_Kodu_x0026_Ad_x01` | Teslimat Kodu&Ad_x01 | Teslimat Kodu&Adı | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Aktif Teslimat |
| 7 | `Konu_x0020_Tipi` | Konu Tipi | Konu Tipi | Choice | Evet | mode=Dropdown Seçenekler: Açık Konu; Bilgi; Risk; Sorun; Önemli Gelişme |
| 8 | `Risk` | Risk | İlişkili Risk Kaydı | Lookup | Hayır | hedef liste=Riskler, gösterilen alan=Açık Risk |
| 9 | `xx` | xx | XX | Boolean | Hayır |  |
| 10 | `Kritiklik_x0020_Seviyesi` | Kritiklik Seviyesi | Kritiklik Seviyesi | Choice | Evet | mode=Dropdown Seçenekler: Düşük; Orta; Yüksek; Kritik |
| 11 | `G_x00fc_ndem_x0020_Giren_x0020_K` | Gündem Giren K | Gündem Giren Kişi | Lookup | Evet | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 12 | `Konu_x0020__x00d6_zeti` | Konu Özeti | Konu Özeti | Note | Evet |  |
| 13 | `G_x00fc_ndeme_x0020_Eklensin_x00` | Gündeme Eklensin_x00 | Gündeme Eklensin mi? | Choice | Evet | mode=RadioButtons Seçenekler: Evet; Hayır |
| 14 | `G_x00fc_ncel_x0020_Not` | Güncel Not | Güncel Not | Note | Hayır |  |
| 15 | `_x00c7_a_x011f_lar_x0020_Not` | Çağlar Not | PP Yönetişim Not | Note | Hayır |  |
| 16 | `Konu_x0020_A_x00e7__x0131_klama` | Konu Açıklama | Konu Açıklama | Note | Hayır |  |
| 17 | `A_x00e7__x0131_klama_x0020_Hafta` | Açıklama Hafta | Açıklama Haftası | Choice | Hayır | mode=Dropdown Seçenekler: 4 Şubat; 11 Şubat; 18 Şubat; 25 Şubat; 4 Mart; 11 Mart; 18 Mart; 25 Mart; 1 Nisan; 8 Nisan; 15 Nisan; 22 Nisan; 29 Nisan; 6 Mayıs; 13 Mayıs; 20 Mayıs; 27 Mayıs; 3 Haziran; 10 Haziran; 17 Haziran; 24 Haziran; 1 Temmuz; 8 Temmuz; 15 Temmuz; 22 Temmuz; 29 Temmuz; 5 Ağustos; 12 Ağustos; 19 Ağustos; 26 Ağustos; 2 Eylül; 9 Eylül; 16 Eylül; 23 Eylül; 30 Eylül; 7 Ekim; 14 Ekim; 21 Ekim; 28 Ekim; 4 Kasım; 11 Kasım; 18 Kasım; 25 Kasım; 2 Aralık; 9 Aralık; 16 Aralık; 23 Aralık; 30 Aralık |
| 18 | `Excel_x0027_e_x0020_Aktar_x0131_` | Excel'e Aktarı | Excel'e Aktarılacak | Boolean | Hayır |  |
| 19 | `Title` | Title | Title | Text | Hayır | max=255 |
| 20 | `Teslimat_x0020_ID` | Teslimat ID | Teslimat ID | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Title |
| 21 | `Talep_x0020_Kodu_x0026_Ad_x0131_` | Talep Kodu&Adı | Talep Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 22 | `Proje_x0020_Kodu` | Proje Kodu | Proje Kodu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Title |
| 23 | `Talep_x0020_Kodu` | Talep Kodu | Talep Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 24 | `_x0034__x0020_Ocak_x0020_2021` | 4 Ocak 2021 | 4 Ocak 2021 | Note | Hayır |  |
| 25 | `_x0031_1_x0020_Ocak_x0020_2021` | 11 Ocak 2021 | 11 Ocak 2021 | Note | Hayır |  |
| 26 | `_x0031_8_x0020_Ocak_x0020_2021` | 18 Ocak 2021 | 18 Ocak 2021 | Note | Hayır |  |
| 27 | `_x0032_5_x0020_Ocak_x0020_2021` | 25 Ocak 2021 | 25 Ocak 2021 | Note | Hayır |  |
| 28 | `_x0036__x0020_Ocak_x0020_2020` | 6 Ocak 2020 | 01 Şubat 2021 | Note | Hayır |  |
| 29 | `_x0031_3_x0020_Ocak_x0020_2020` | 13 Ocak 2020 | 08 Şubat 2021 | Note | Hayır |  |
| 30 | `_x0032_0_x0020_Ocak_x0020_2020` | 20 Ocak 2020 | 15 Şubat 2021 | Note | Hayır |  |
| 31 | `_x0032_7_x0020_Ocak_x0020_2020` | 27 Ocak 2020 | 22 Şubat 2021 | Note | Hayır |  |
| 32 | `_x0032_5_x0020_Mart_x0020_2019` | 25 Mart 2019 | 01 Mart 2021 | Note | Hayır |  |
| 33 | `_x0031__x0020_Nisan_x0020_2019` | 1 Nisan 2019 | 08 Mart 2021 | Note | Hayır |  |
| 34 | `_x0038__x0020_Nisan_x0020_2019` | 8 Nisan 2019 | 15 Mart 2021 | Note | Hayır |  |
| 35 | `_x0031_5_x0020_Nisan_x0020_2019` | 15 Nisan 2019 | 22 Mart 2021 | Note | Hayır |  |
| 36 | `_x0032_2_x0020_Nisan_x0020_2019` | 22 Nisan 2019 | 29 Mart 2021 | Note | Hayır |  |
| 37 | `_x0032_9_x0020_Nisan_x0020_2019` | 29 Nisan 2019 | 05 Nisan 2021 | Note | Hayır |  |
| 38 | `_x0036__x0020_May_x0131_s_x0020_` | 6 Mayıs  | 12 Nisan 2021 | Note | Hayır |  |
| 39 | `_x0031_3_x0020_May_x0131_s_x0020` | 13 Mayıs_x0020 | 19 Nisan 2021 | Note | Hayır |  |
| 40 | `_x0032_0_x0020_May_x0131_s_x0020` | 20 Mayıs_x0020 | 26 Nisan 2021 | Note | Hayır |  |
| 41 | `_x0032_7_x0020_May_x0131_s_x0020` | 27 Mayıs_x0020 | 03 Mayıs 2021 | Note | Hayır |  |
| 42 | `_x0033__x0020_Haziran_x0020_2019` | 3 Haziran 2019 | 10 Mayıs 2021 | Note | Hayır |  |
| 43 | `_x0031_0_x0020_Haziran_x0020_201` | 10 Haziran 201 | 17 Mayıs 2021 | Note | Hayır |  |
| 44 | `_x0031_7_x0020_Haziran_x0020_201` | 17 Haziran 201 | 24 Mayıs 2021 | Note | Hayır |  |
| 45 | `_x0032_4_x0020_Haziran_x0020_201` | 24 Haziran 201 | 31 Mayıs 2021 | Note | Hayır |  |
| 46 | `_x0031__x0020_Temmuz_x0020_2019` | 1 Temmuz 2019 | 07 Haziran 2021 | Note | Hayır |  |
| 47 | `_x0038__x0020_Temmuz_x0020_2019` | 8 Temmuz 2019 | 14 Haziran 2021 | Note | Hayır |  |
| 48 | `_x0031_5_x0020_Temmuz_x0020_2019` | 15 Temmuz 2019 | 21 Haziran 2021 | Note | Hayır |  |
| 49 | `_x0032_2_x0020_Temmuz_x0020_2019` | 22 Temmuz 2019 | 28 Haziran 2021 | Note | Hayır |  |
| 50 | `_x0032_9_x0020_Temmuz_x0020_2019` | 29 Temmuz 2019 | 05 Temmuz 2021 | Note | Hayır |  |
| 51 | `_x0035__x0020_A_x011f_ustos_x002` | 5 Ağustos_x002 | 12 Temmuz 2021 | Note | Hayır |  |
| 52 | `_x0031_2_x0020_A_x011f_ustos_x00` | 12 Ağustos_x00 | 19 Temmuz 2021 | Note | Hayır |  |
| 53 | `_x00d6_ncelikli_x0020_G_x00fc_nd` | Öncelikli Günd | Öncelikli Gündem | Choice | Evet | mode=RadioButtons Seçenekler: Standart; Yapay Zeka; Kripton; Experian Power Curve; KUPA; Gelir / Komisyon Arttırıcı; Bulgu (Sızma Testleri vb.) |
| 54 | `_x0031_9_x0020_A_x011f_ustos_x00` | 19 Ağustos_x00 | 26 Temmuz 2021 | Note | Hayır |  |
| 55 | `_x0032_6_x0020_A_x011f_ustos_x00` | 26 Ağustos_x00 | 02 Ağustos 2021 | Note | Hayır |  |
| 56 | `_x0032__x0020_Eyl_x00fc_l_x0020_` | 2 Eylül  | 09 Ağustos 2021 | Note | Hayır |  |
| 57 | `_x0039__x0020_Eyl_x00fc_l_x0020_` | 9 Eylül  | 16 Ağustos 2021 | Note | Hayır |  |
| 58 | `_x0031_6_x0020_Eyl_x00fc_l_x0020` | 16 Eylül_x0020 | 23 Ağustos 2021 | Note | Hayır |  |
| 59 | `_x0032_3_x0020_Eyl_x00fc_l_x0020` | 23 Eylül_x0020 | 30 Ağustos 2021 | Note | Hayır |  |
| 60 | `_x0033_0_x0020_Eyl_x00fc_l_x0020` | 30 Eylül_x0020 | 06 Eylül 2021 | Note | Hayır |  |
| 61 | `_x0037__x0020_Ekim_x0020_2019` | 7 Ekim 2019 | 13 Eylül 2021 | Note | Hayır |  |
| 62 | `_x0031_4_x0020_Ekim_x0020_2019` | 14 Ekim 2019 | 20 Eylül 2021 | Note | Hayır |  |
| 63 | `_x0032_1_x0020_Ekim_x0020_2019` | 21 Ekim 2019 | 27 Eylül 2021 | Note | Hayır |  |
| 64 | `_x0032_8_x0020_Ekim_x0020_2019` | 28 Ekim 2019 | 04 Ekim 2021 | Note | Hayır |  |
| 65 | `_x0034__x0020_Kas_x0131_m_x0020_` | 4 Kasım  | 11 Ekim 2021 | Note | Hayır |  |
| 66 | `_x0031_1_x0020_Kas_x0131_m_x0020` | 11 Kasım_x0020 | 18 Ekim 2021 | Note | Hayır |  |
| 67 | `_x0031_8_x0020_Kas_x0131_m_x0020` | 18 Kasım_x0020 | 25 Ekim 2021 | Note | Hayır |  |
| 68 | `_x0032_5_x0020_Kas_x0131_m_x0020` | 25 Kasım_x0020 | 01 Kasım 2021 | Note | Hayır |  |
| 69 | `_x0032__x0020_Aral_x0131_k_x0020` | 2 Aralık_x0020 | 08 Kasım 2021 | Note | Hayır |  |
| 70 | `_x0039__x0020_Aral_x0131_k_x0020` | 9 Aralık_x0020 | 15 Kasım 2021 | Note | Hayır |  |
| 71 | `_x0031_6_x0020_Aral_x0131_k_x002` | 16 Aralık_x002 | 22 Kasım 2021 | Note | Hayır |  |
| 72 | `_x0032_3_x0020_Aral_x0131_k_x002` | 23 Aralık_x002 | 29 Kasım 2021 | Note | Hayır |  |
| 73 | `_x0033_0_x0020_Aral_x0131_k_x002` | 30 Aralık_x002 | 06 Aralık 2021 | Note | Hayır |  |
| 74 | `_x0036__x0020_Ocak_x0020_2019` | 6 Ocak 2019 | 13 Aralık 2021 | Note | Hayır |  |
| 75 | `_x0031_3_x0020_Ocak_x0020_2019` | 13 Ocak 2019 | 20 Aralık 2021 | Note | Hayır |  |
| 76 | `_x0032_0_x0020_Ocak_x0020_2019` | 20 Ocak 2019 | 27 Aralık 2021 | Note | Hayır |  |
| 77 | `_x0032_7_x0020_Ocak_x0020_2019` | 27 Ocak 2019 | 03 Ocak 2022 | Note | Hayır |  |
| 78 | `_x0031_4_x0020_Aral_x0131_k_x002` | 14 Aralık_x002 | 10 Ocak 2022 | Note | Hayır |  |
| 79 | `_x0032_1_x0020_Aral_x0131_k_x002` | 21 Aralık_x002 | 17 Ocak 2022 | Note | Hayır |  |
| 80 | `_x0032_8_x0020_Aral_x0131_k_x002` | 28 Aralık_x002 | 24 Ocak 2022 | Note | Hayır |  |
| 81 | `Select` | Select | Select | MultiChoice | Hayır | mode=Multi Seçenekler: Enter Choice #1; Enter Choice #2; Enter Choice #3 |
| 82 | `Ar_x015f_iv_x0020_Notlar` | Arşiv Notlar | Arşiv Notlar | Note | Hayır |  |
| 83 | `_x00d6_ncelikli_x0020_G_x00fc_nd0` | Öncelikli Günd0 | Öncelikli Gündem ID | Number | Hayır |  |
| 84 | `Toplant_x0131__x0020_Tarihi` | Toplantı Tarihi | Toplantı Tarihi | DateTime | Evet | format=DateOnly |
| 85 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 86 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 87 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 88 | `Sorumlu_x0020_Direkt_x00f6_rl_x01` | Sorumlu Direktörl_x01 | Sorumlu Direktörlük:Direktör/Birim Müdürü | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktör/Birim_x00200 |
| 89 | `Sorumlu_x0020_Direkt_x00f6_rl_x02` | Sorumlu Direktörl_x02 | Sorumlu Direktörlük:GMY (T) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=GMY (T) |
| 90 | `Sorumlu_x0020_Direkt_x00f6_rl_x03` | Sorumlu Direktörl_x03 | Sorumlu Direktörlük:Portföy Yöneticisi (WT) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Portföy Yöneti |
| 91 | `Proje_x0020_Kodu_x003a_Proje_x000` | Proje Kodu:Proje_x000 | Proje Kodu:Proje Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 92 | `Teslimat_x0020_ID_x003a_Teslimat0` | Teslimat ID:Teslimat0 | Teslimat ID:Teslimat Adı | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Adı |
| 93 | `Talep_x0020_Kodu_x003a_Talep_x00` | Talep Kodu:Talep_x00 | Talep Kodu:Talep Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 94 | `Talep_x0020_Ad_x0131__x003a_Tale` | Talep Adı:Tale | Talep Adı:Talep Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Adı |
| 95 | `ID` | ID | ID | Counter | Hayır |  |
| 96 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 97 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 98 | `Created` | Created | Created | DateTime | Hayır |  |
| 99 | `Author` | Author | Created By | User | Hayır |  |
| 100 | `Editor` | Editor | Modified By | User | Hayır |  |
| 101 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 102 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 103 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 104 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 105 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 106 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 107 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 108 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 109 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 110 | `LinkTitleNoMenu` | LinkTitleNoMenu | Title | Computed | Hayır |  |
| 111 | `LinkTitle` | LinkTitle | Title | Computed | Hayır |  |
| 112 | `LinkTitle2` | LinkTitle2 | Title | Computed | Hayır | Gizli |
| 113 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 114 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 115 | `Order` | Order | Order | Number | Hayır | Gizli |
| 116 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 117 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 118 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 119 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 120 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 121 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 122 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 123 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 124 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 125 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 126 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 127 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 128 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 129 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 130 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 131 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 132 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 133 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 134 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 135 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 136 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 137 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 138 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 139 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 140 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 141 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 142 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 143 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 144 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 145 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 146 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 147 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 148 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 149 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Ürün Adı` (Choice, Dropdown):
  - mAistro AI
  - Visualyze
  - Sofie NLP
  - Plateau Platform
  - Agri
  - B2B Pazaryeri Platformu (Emtia)
  - Digital Onboarding
  - Faktoring Platform
  - Chronos
  - Lokum
  - Tedarikçi Finansmanı
  - Portfolio Plateau
  - Diğer
- `Konu Tipi` (Choice, Dropdown):
  - Açık Konu
  - Bilgi
  - Risk
  - Sorun
  - Önemli Gelişme
- `Kritiklik Seviyesi` (Choice, Dropdown):
  - Düşük
  - Orta
  - Yüksek
  - Kritik
- `Gündeme Eklensin mi?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Açıklama Haftası` (Choice, Dropdown):
  - 4 Şubat
  - 11 Şubat
  - 18 Şubat
  - 25 Şubat
  - 4 Mart
  - 11 Mart
  - 18 Mart
  - 25 Mart
  - 1 Nisan
  - 8 Nisan
  - 15 Nisan
  - 22 Nisan
  - 29 Nisan
  - 6 Mayıs
  - 13 Mayıs
  - 20 Mayıs
  - 27 Mayıs
  - 3 Haziran
  - 10 Haziran
  - 17 Haziran
  - 24 Haziran
  - 1 Temmuz
  - 8 Temmuz
  - 15 Temmuz
  - 22 Temmuz
  - 29 Temmuz
  - 5 Ağustos
  - 12 Ağustos
  - 19 Ağustos
  - 26 Ağustos
  - 2 Eylül
  - 9 Eylül
  - 16 Eylül
  - 23 Eylül
  - 30 Eylül
  - 7 Ekim
  - 14 Ekim
  - 21 Ekim
  - 28 Ekim
  - 4 Kasım
  - 11 Kasım
  - 18 Kasım
  - 25 Kasım
  - 2 Aralık
  - 9 Aralık
  - 16 Aralık
  - 23 Aralık
  - 30 Aralık
- `Öncelikli Gündem` (Choice, RadioButtons):
  - Standart
  - Yapay Zeka
  - Kripton
  - Experian Power Curve
  - KUPA
  - Gelir / Komisyon Arttırıcı
  - Bulgu (Sızma Testleri vb.)
- `Select` (MultiChoice, checkbox/multi):
  - Enter Choice #1
  - Enter Choice #2
  - Enter Choice #3

---

<a id="liste-18"></a>
## 18. Proje Statü

- **Entity type:** Proje_x0020_StatList
- **GUID:** fcd959c8-a4a5-4142-bbcb-0d4541e23c0c
- **URL:** http://pys.softtech/kby/Lists/Proje Stat
- **Kayıt sayısı:** 2047
- **Alan sayısı:** 72

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 2 | `Title` | Title | Title | Text | Hayır | max=255 |
| 3 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 4 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 5 | `Proje_x0020_Kodu_x0026_Ad_x0131_` | Proje Kodu&Adı | Proje Kodu&Adı | Lookup | Evet | hedef liste=Projeler, gösterilen alan=Proje Kodu&Adı |
| 6 | `Proje_x0020_Kodu_x0026_Ad_x0131_0` | Proje Kodu&Adı0 | Proje Kodu&Adı:Başlangıç (Plan) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=MP Baseline Ba_x015f |
| 7 | `Proje_x0020_Kodu_x0026_Ad_x0131_1` | Proje Kodu&Adı1 | Proje Kodu&Adı:Bitiş (Plan/Gerçek) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=MP Baseline Biti_x01 |
| 8 | `Proje_x0020_Kodu_x0026_Ad_x0131_2` | Proje Kodu&Adı2 | Proje Kodu&Adı:Durum (CT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 9 | `Proje_x0020_Kodu_x0026_Ad_x0131_3` | Proje Kodu&Adı3 | Proje Kodu&Adı:Başlangıç (Protokol) (WD) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Başlangıç_x0020 |
| 10 | `Ge_x00e7_ti_x011f_imiz_x0020_D_x` | Geçtiğimiz D_x | Geçtiğimiz Dönem Yapılanlar | Note | Evet |  |
| 11 | `Devam_x0020_Eden_x0020_Konular` | Devam Eden Konular | Devam Eden Konular | Note | Evet |  |
| 12 | `Gelecek_x0020_D_x00f6_nem_x0020_` | Gelecek Dönem  | Gelecek Dönem Yapılacaklar | Note | Evet |  |
| 13 | `Toplant_x0131__x0020_Tarihi` | Toplantı Tarihi | Toplantı Tarihi | DateTime | Evet | format=DateOnly |
| 14 | `Proje_x0020_Kodu_x0026_Ad_x0131_4` | Proje Kodu&Adı4 | Proje Kodu&Adı:Proje Yöneticisi (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 15 | `Proje_x0020_Kodu_x0026_Ad_x0131_5` | Proje Kodu&Adı5 | Proje Kodu&Adı:Ana Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Sorumlu Direkt_x5 |
| 16 | `Bankaya_x0020_Raporlanabilir` | Bankaya Raporlanabilir | Bankaya Raporlanabilir | Boolean | Hayır |  |
| 17 | `Proje_x0020_Kodu_x0026_Ad_x0131_6` | Proje Kodu&Adı6 | Proje Kodu&Adı:YHL(WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=YHL(WT) |
| 18 | `ID` | ID | ID | Counter | Hayır |  |
| 19 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 20 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 21 | `Created` | Created | Created | DateTime | Hayır |  |
| 22 | `Author` | Author | Created By | User | Hayır |  |
| 23 | `Editor` | Editor | Modified By | User | Hayır |  |
| 24 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 25 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 26 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 27 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 28 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 29 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 30 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 31 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 32 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 33 | `LinkTitleNoMenu` | LinkTitleNoMenu | Title | Computed | Hayır |  |
| 34 | `LinkTitle` | LinkTitle | Title | Computed | Hayır |  |
| 35 | `LinkTitle2` | LinkTitle2 | Title | Computed | Hayır | Gizli |
| 36 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 37 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 38 | `Order` | Order | Order | Number | Hayır | Gizli |
| 39 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 40 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 41 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 42 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 43 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 44 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 45 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 46 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 47 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 48 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 49 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 50 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 51 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 52 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 53 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 54 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 55 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 56 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 57 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 58 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 59 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 60 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 61 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 62 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 63 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 64 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 65 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 66 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 67 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 68 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 69 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 70 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 71 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 72 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

---

<a id="liste-19"></a>
## 19. Projeler

- **Entity type:** ProjelerList
- **GUID:** 2588994f-9d5b-44d4-8911-b48dc34982ab
- **URL:** http://pys.softtech/kby/Lists/Projeler
- **Kayıt sayısı:** 859
- **Alan sayısı:** 315

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x` | Yürürlükteki_x | Yürürlükteki Protokol | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=LinkTitleNoMenu |
| 2 | `Kar_x0131_nca_x0020_In_x0131_tia` | Karınca Inıtia | Karınca Inıtiative ID | Text | Hayır | max=255 |
| 3 | `Kar_x0131_nca_x0020_Cluster` | Karınca Cluster | Karınca Cluster | Text | Hayır | max=255 |
| 4 | `Title` | Title | Proje Kodu | Text | Evet | max=255 |
| 5 | `Proje_x0020_Ad_x0131_` | Proje Adı | Proje Adı | Text | Evet | max=255 |
| 6 | `JIRA_x0020_Proje_x0020_Linki` | JIRA Proje Linki | JIRA Proje Linki | Text | Evet | max=255 |
| 7 | `Proje_x0020_Konusu` | Proje Konusu | Proje Konusu | Note | Evet |  |
| 8 | `MP_x0020_Baseline_x0020_Ba_x015f` | MP Baseline Ba_x015f | Başlangıç (Plan) | DateTime | Evet | format=DateOnly |
| 9 | `MP_x0020_Baseline_x0020_Biti_x01` | MP Baseline Biti_x01 | Bitiş (Plan/Gerçek) | DateTime | Evet | format=DateOnly |
| 10 | `Ana_x0020_Uygulama_x0020_Kodu` | Ana Uygulama Kodu | Ana Uygulama Kodu | Lookup | Hayır | hedef liste=Uygulama Portföyü, gösterilen alan=LinkTitleNoMenu |
| 11 | `_x0130_lgili_x0020_Uygulamalar` | İlgili Uygulamalar | İlgili Uygulamalar | LookupMulti | Hayır | hedef liste=Uygulama Portföyü, gösterilen alan=LinkTitleNoMenu |
| 12 | `B_x00fc_y_x00fc_kl_x00fc_k` | Büyüklük | Büyüklük | Choice | Hayır | mode=Dropdown Seçenekler: 1-2 Ay; 2-4 Ay; 4-8 Ay; >8 Ay |
| 13 | `B_x00fc_t_x00e7_e` | Bütçe | Bütçe | Choice | Hayır | mode=Dropdown Seçenekler: 40-100 ag; 101-300 ag; 301-600 ag; >600 ag |
| 14 | `Proje_x0020_Sahibi_x0020_B_x00f6` | Proje Sahibi B_x00f6 | Proje Sahibi Bölüm | LookupMulti | Hayır | hedef liste=Bölümler, gösterilen alan=LinkTitleNoMenu |
| 15 | `Proje_x0020_Sponsoru` | Proje Sponsoru | Proje Sponsoru | Text | Hayır | max=255 |
| 16 | `Proje_x0020_Sahibi_x0020_Y_x00f6` | Proje Sahibi Y_x00f6 | Proje Sahibi Yönetici | Text | Hayır | max=255 |
| 17 | `Proje_x0020_Y_x00f6_neticisi_x00` | Proje Yöneticisi_x00 | Proje Yöneticisi | Lookup | Evet | hedef liste=Kişi Listesi, gösterilen alan=LinkTitleNoMenu |
| 18 | `Product_x0020_Owner` | Product Owner | Product Owner | Text | Hayır | max=255 |
| 19 | `Proje_x0020_Y_x00f6_netim_x0020_` | Proje Yönetim  | Proje Yönetim Tipi | Choice | Hayır | mode=RadioButtons Seçenekler: A; B; C; D |
| 20 | `Durum_x0020__x0028_PY_x0029_` | Durum (PY) | Durum (PY) | Choice | Evet | mode=Dropdown Seçenekler: Başlamadı; Planlama; Yetkili Onayı: Yürütme; Yetkili Onayı: Tamamlandı; Yetkili Onayı: Askıda; Yetkili Onayı: İptal |
| 21 | `Durum` | Durum | Durum | Choice | Evet | mode=RadioButtons Seçenekler: Başlamadı; Planlama; Yürütme; Tamamlandı; Askıda; İptal; Otomatik Açılış |
| 22 | `M_x00fc__x015f_teri` | Müşteri | Müşteri | Text | Evet | max=255 |
| 23 | `Agile` | Agile | Yönetim Modeli | Choice | Evet | mode=Dropdown Seçenekler: WATERFALL; AGILE; FAST SPEED; KANBAN; BELİRLENMEDİ |
| 24 | `Gecikme_x0020_A_x00e7__x0131_kla` | Gecikme Açıkla | Gecikme Açıklaması | Note | Hayır |  |
| 25 | `G_x00fc_ncel_x0020_Planlanan_x00` | Güncel Planlanan_x00 | Güncel Planlanan Bitiş Ayı | Calculated | Hayır | formula==IF(MP Baseline Biti_x01<>"",TEXT(MP Baseline Biti_x01,"yyyy")&TEXT(MP Baseline Biti_x01,"mm"),"190001") (sonuç: Text) |
| 26 | `_x0032_016_x0020_ve_x0020__x00d6` | 2016 ve _x00d6 | FSE: 2018 Öncesi | Number | Hayır |  |
| 27 | `_x0032_017_x0020_Ocak_x0020_Fatu` | 2017 Ocak Fatu | FSE: 2018 Ocak | Number | Hayır |  |
| 28 | `_x0032_017_x0020__x015e_ubat_x00` | 2017 Şubat_x00 | FSE: 2018 Şubat | Number | Hayır |  |
| 29 | `_x0032_017_x0020_Mart_x0020_Fatu` | 2017 Mart Fatu | FSE: 2018 Mart | Number | Hayır |  |
| 30 | `_x0032_017_x0020_Nisan_x0020_Fat` | 2017 Nisan Fat | FSE: 2018 Nisan | Number | Hayır |  |
| 31 | `_x0032_017_x0020_May_x0131_s_x00` | 2017 Mayıs_x00 | FSE: 2018 Mayıs | Number | Hayır |  |
| 32 | `_x0032_017_x0020_Haziran_x0020_F` | 2017 Haziran F | FSE: 2018 Haziran | Number | Hayır |  |
| 33 | `_x0032_017_x0020_Temmuz_x0020_Fa` | 2017 Temmuz Fa | FSE: 2018 Temmuz | Number | Hayır |  |
| 34 | `_x0032_017_x0020_A_x011f_ustos_x` | 2017 Ağustos_x | FSE: 2018 Ağustos | Number | Hayır |  |
| 35 | `_x0032_017_x0020_Eyl_x00fc_l_x00` | 2017 Eylül_x00 | FSE: 2018 Eylül | Number | Hayır |  |
| 36 | `_x0032_017_x0020_Ekim_x0020_Fatu` | 2017 Ekim Fatu | FSE: 2018 Ekim | Number | Hayır |  |
| 37 | `_x0032_017_x0020_Kas_x0131_m_x00` | 2017 Kasım_x00 | FSE: 2018 Kasım | Number | Hayır |  |
| 38 | `_x0032_017_x0020_Aral_x0131_k_x0` | 2017 Aralık_x0 | FSE: 2018 Aralık | Number | Hayır |  |
| 39 | `FSE_x003a__x0020_2019_x0020_Ocak` | FSE: 2019 Ocak | FSE: 2019 Ocak | Number | Hayır |  |
| 40 | `FSE_x003a__x0020_2019_x0020__x01` | FSE: 2019 _x01 | FSE: 2019 Şubat | Number | Hayır |  |
| 41 | `FSE_x003a__x0020_2019_x0020_Mart` | FSE: 2019 Mart | FSE: 2019 Mart | Number | Hayır |  |
| 42 | `FSE_x003a__x0020_2019_x0020_Nisa` | FSE: 2019 Nisa | FSE: 2019 Nisan | Number | Hayır |  |
| 43 | `FSE_x003a__x0020_2019_x0020_May_` | FSE: 2019 May_ | FSE: 2019 Mayıs | Number | Hayır |  |
| 44 | `FSE_x003a__x0020_2019_x0020_Hazi` | FSE: 2019 Hazi | FSE: 2019 Haziran | Number | Hayır |  |
| 45 | `FSE_x003a__x0020_2019_x0020_Temm` | FSE: 2019 Temm | FSE: 2019 Temmuz | Number | Hayır |  |
| 46 | `FSE_x003a__x0020_2019_x0020_A_x0` | FSE: 2019 A_x0 | FSE: 2019 Ağustos | Number | Hayır |  |
| 47 | `FSE_x003a__x0020_2019_x0020_Eyl_` | FSE: 2019 Eyl_ | FSE: 2019 Eylül | Number | Hayır |  |
| 48 | `FSE_x003a__x0020_2019_x0020_Ekim` | FSE: 2019 Ekim | FSE: 2019 Ekim | Number | Hayır |  |
| 49 | `Toplam_x0020_Faturalanan_x0020_S` | Toplam Faturalanan S | FSE: Toplam | Calculated | Hayır | formula==FSE: ToplamOnceki+FSE: SonAy (sonuç: Number) |
| 50 | `Rapor_x0020_Tarihi` | Rapor Tarihi | Rapor Tarihi | DateTime | Hayır | format=DateOnly |
| 51 | `Tamamlanan_x0020_Adet_x0020_Dahi` | Tamamlanan Adet Dahi | Protokol Softtech Kalan Efor | Calculated | Hayır | formula==Protokol SoftTech Ef-Toplam Faturalanan S (sonuç: Number) |
| 52 | `Status_x0020_Updates` | Status Updates | Status Updates | Note | Hayır |  |
| 53 | `Next_x0020_Steps` | Next Steps | Next Steps | Note | Hayır |  |
| 54 | `Ar_x002d_Ge_x0020_Proje_x0020_No` | Ar-Ge Proje No | Ar-Ge Proje Kodu | LookupMulti | Hayır | hedef liste=TGB Projeleri, gösterilen alan=LinkTitleNoMenu |
| 55 | `_x00d6_nceki_x0020_TK_x0020_Proj` | Önceki TK Proj | Önceki Ar-Ge Proje Kodu | LookupMulti | Hayır | hedef liste=TGB Projeleri, gösterilen alan=Title |
| 56 | `Proje_x0020_Lokasyonu` | Proje Lokasyonu | Projenin Ağırlıklı Lokasyonu (Ar-Ge) | MultiChoice | Hayır | mode=Multi Seçenekler: Hacettepe TK; İTÜ TK; TUTOM; TUTOM AGM; Garage; VYB; Kule; Kıbrıs Teknokent |
| 57 | `Ar_x002d_Ge_x0020_Durum` | Ar-Ge Durum | Ar-Ge Durum | Choice | Hayır | mode=Dropdown Seçenekler: AGM Projesi; Teknokent Projesi; İstisna Dışı |
| 58 | `AGM_x002f_Teknokent_x0020_A_x00e` | AGM/Teknokent A_x00e | Ar-Ge Açıklama | Note | Hayır |  |
| 59 | `Teknokent_x0020_Ba_x011f_lant_x0` | Teknokent Bağlant_x0 | Ar-Ge Projesine Bağlantı Tarihi | DateTime | Hayır | format=DateOnly |
| 60 | `Projenin_x0020_Hedefleri_x0020_v` | Projenin Hedefleri v | Projenin Hedefleri ve Kapsamı | Note | Hayır |  |
| 61 | `Kapsam_x0020_D_x0131__x015f__x01` | Kapsam Dış_x01 | Kapsam Dışı Olan Konular | Note | Hayır |  |
| 62 | `_x00dc_r_x00fc_n_x0020_Tan_x0131` | Ürün Tan_x0131 | Ürün Tanımı | Note | Hayır |  |
| 63 | `Varsay_x0131_mlar_x0020_ve_x0020` | Varsayımlar ve_x0020 | Varsayımlar ve Kısıtlar | Note | Hayır |  |
| 64 | `Ba_x015f_ar_x0131__x0020_Kriterl` | Başarı Kriterl | Başarı Kriterleri | Note | Hayır |  |
| 65 | `Durum_x0020__x0028_C_x0029_` | Durum (C) | Durum (CT) | Calculated | Hayır | formula==Durum (sonuç: Text) |
| 66 | `Y_x00f6_netim_x0020_Modeli_x0020` | Yönetim Modeli_x0020 | Yönetim Modeli (CT) | Calculated | Hayır | formula==Agile (sonuç: Text) |
| 67 | `Ba_x015f_lang_x0131__x00e7__x0020` | Başlangıç_x0020 | Başlangıç (Protokol) (WD) | DateTime | Hayır | format=DateOnly |
| 68 | `Biti_x015f__x0020_Tarihi_x0020__` | Bitiş Tarihi _ | Bitiş (Protokol) (WD) | DateTime | Hayır | format=DateOnly |
| 69 | `Protokol_x0020_Onay` | Protokol Onay | Protokol Onay? (WT) | Text | Hayır | max=20 |
| 70 | `Protokol_x0020_Onay_x0020_Tarihi` | Protokol Onay Tarihi | Protokol Onay Tarihi (WD) | DateTime | Hayır | format=DateOnly |
| 71 | `Created_x0020__x0028_Protokol_x0` | Created (Protokol_x0 | Created (Protokol) (WD) | DateTime | Hayır | format=DateOnly |
| 72 | `Harcanan_x0020_Efor_x0020__x0028` | Harcanan Efor _x0028 | Softtech Kalan Efor % (WN) | Number | Hayır |  |
| 73 | `Kalan_x0020_Zaman_x0020__x0025__` | Kalan Zaman %_ | Kalan Zaman % (WN) | Number | Hayır |  |
| 74 | `Kalan_x0020_Zaman_x0020__x0028_W` | Kalan Zaman (W | Kalan Gün (WN) | Number | Hayır |  |
| 75 | `Protokol_x0020_SoftTech_x0020_Ef` | Protokol SoftTech Ef | Protokol Softtech Efor (WN) | Number | Hayır |  |
| 76 | `Protokol_x0020_Toplam_x0020_Efor` | Protokol Toplam Efor | Protokol Toplam Efor (WN) | Number | Hayır |  |
| 77 | `_x00d6_ng_x00f6_r_x00fc_len_x0021` | Öngörülen_x0021 | Öngörülen Bitiş (WD) | DateTime | Hayır | format=DateOnly |
| 78 | `Proje_x0020_Y_x00f6_neticisi` | Proje Yöneticisi | Proje Yöneticisi (WT) | Text | Hayır | max=255 |
| 79 | `Ayl_x0131_k_x0020_Efor_x0020_Har` | Aylık Efor Har | Aylık Ortalama Harcanan (WN) | Number | Hayır |  |
| 80 | `Harcanan_x0020_Ay_x0020__x0028_W` | Harcanan Ay (W | Harcanan Ay (WN) | Number | Hayır |  |
| 81 | `Ayl_x0131_k_x0020_Ortalama_x0020` | Aylık Ortalama_x0020 | Aylık Ortalama Planlanan (WN) | Number | Hayır |  |
| 82 | `_x00d6_ng_x00f6_r_x00fc_len_x002` | Öngörülen_x002 | Öngörülen Softtech Efor (WN) | Number | Hayır |  |
| 83 | `Takvim_x0020_Durumu_x0020__x0028` | Takvim Durumu _x0028 | Takvim Durumu (WT) | Text | Hayır | max=255 |
| 84 | `B_x00fc_t_x00e7_e_x0020_Durumu_x` | Bütçe Durumu_x | Bütçe Durumu (WT) | Text | Hayır | max=255 |
| 85 | `Protokol_x0020_Durumu_x0020__x00` | Protokol Durumu _x00 | Protokol Durumu (WT) | Text | Hayır | max=255 |
| 86 | `Faturalama_x0020_Durumu_x0020__x` | Faturalama Durumu _x | Faturalama Durumu (WT) | Text | Hayır | max=255 |
| 87 | `Biti_x015f__x0020_Protokol_x002d` | Bitiş Protokol_x002d | Bitiş Protokol-Plan (WN) | Number | Hayır |  |
| 88 | `Ba_x011f_l_x0131__x0020_Talep` | Bağlı Talep | Bağlı Talep: Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 89 | `Ana_x0020_Sorumlu_x0020_Direkt_x` | Ana Sorumlu Direkt_x | Ana Sorumlu Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Aktif Direktörl_x00f |
| 90 | `TPY_x0020__x0130__x015f_lem` | TPY İşlem | Yetkili İşlemi | Choice | Hayır | mode=Dropdown Seçenekler: OK; Onay Bekliyor; Onay Talebi İletildi |
| 91 | `Proje_x0020_Kritik_x0020_Konu` | Proje Kritik Konu | PDK Kritik Konu | Choice | Hayır | mode=Dropdown Seçenekler: Var; Yok |
| 92 | `DuyuruYapildimi` | DuyuruYapildimi | DuyuruYapilacakmi | Choice | Hayır | mode=Dropdown Seçenekler: Yapılmayacak; Yapılacak; Yapıldı |
| 93 | `Proje_x0020_Kodu_x0026_Ad_x0131_` | Proje Kodu&Adı | Proje Kodu&Adı | Calculated | Hayır | formula==Title&" - "&Proje Adı (sonuç: Text) |
| 94 | `Next_x0020_Steps_x0020__x0028_WT` | Next Steps (WT | Next Steps (WT) | Note | Hayır |  |
| 95 | `Next_x0020_Step_x0020__x0028_SGT` | Next Step (SGT | Next Steps (SGT) | DateTime | Hayır | format=DateTime |
| 96 | `Status_x0020_Updates_x0020__x002` | Status Updates _x002 | Status Updates (WT) | Note | Hayır |  |
| 97 | `Status_x0020_Updates_x0020__x0020` | Status Updates _x0020 | Status Updates (SGT) | DateTime | Hayır | format=DateTime |
| 98 | `D_x0131__x015f__x0020_Proje_x002` | Dış Proje_x002 | Dış Proje Baseline Tarihi | DateTime | Hayır | format=DateOnly |
| 99 | `Ba_x015f_lang_x0131__x00e7__x002` | Başlangıç_x002 | Başlangıç (Plan) (BL) | DateTime | Hayır | format=DateOnly |
| 100 | `Biti_x015f__x0020__x0028_Plan_x0` | Bitiş (Plan_x0 | Bitiş (Plan/Gerçek) (BL) | Text | Hayır | max=255 |
| 101 | `S_x00f6_zle_x015f_me_x0020_Tarih` | Sözleşme Tarih | Sözleşme Tarihi | DateTime | Hayır | format=DateOnly |
| 102 | `S_x00f6_zle_x015f_me_x0020_Tarih0` | Sözleşme Tarih0 | Sözleşme Tarihi (BL) | DateTime | Hayır | format=DateOnly |
| 103 | `Status_x0020_Updates_x0020__x0021` | Status Updates _x0021 | PDK Kritik Konu Açıklama | Note | Hayır |  |
| 104 | `_x0032_019_x0020_T_x00fc_m_x0020` | 2019 Tüm_x0020 | 2019 Tüm MP dahil mi? (WT) | Text | Hayır | max=255 |
| 105 | `Talep_x0020_Kapasite_x0020_Kodu_` | Talep Kapasite Kodu_ | Talep Kapasite Kodu (BL) (WT) | Text | Hayır | max=255 |
| 106 | `Master_x0020_Plan_x0020_Y_x0131_` | Master Plan Yı | Master Plan Yılı (BL) (WT) | Text | Hayır | max=255 |
| 107 | `Softtech_x002f_BT_x0020__x0028_W` | Softtech/BT (W | Softtech/BT (WT) | Text | Hayır | max=255 |
| 108 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 109 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 110 | `LinkTitleNoMenu` | LinkTitleNoMenu | Proje Kodu | Computed | Hayır |  |
| 111 | `LinkTitle` | LinkTitle | Proje Kodu | Computed | Hayır |  |
| 112 | `LinkTitle2` | LinkTitle2 | Proje Kodu | Computed | Hayır | Gizli |
| 113 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 114 | `Protokol_x0020_Say_x0131_s_x0131` | Protokol Sayıs_x0131 | Protokol Sayısı | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Proje Kodu0 |
| 115 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x0` | Yürürlükteki_x0 | Protokol Onay Tarihi | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Onay Tarihi |
| 116 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x1` | Yürürlükteki_x1 | Protokol Toplam Efor | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Toplam Efor (P |
| 117 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x2` | Yürürlükteki_x2 | Başlangıç (Protokol) | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Başlangıç_x002 |
| 118 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x3` | Yürürlükteki_x3 | Bitiş (Protokol) | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Bitiş (Protoko |
| 119 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x4` | Yürürlükteki_x4 | Protokol Tipi | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Tip (C) |
| 120 | `Ar_x002d_Ge_x0020_Proje_x0020_No0` | Ar-Ge Proje No0 | TK Proje Adı | LookupMulti | Hayır | hedef liste=TGB Projeleri, gösterilen alan=TK Proje Adı |
| 121 | `Ar_x002d_Ge_x0020_Proje_x0020_No1` | Ar-Ge Proje No1 | TK Proje Başlangıç | LookupMulti | Hayır | hedef liste=TGB Projeleri, gösterilen alan=TK Proje Başla |
| 122 | `Ar_x002d_Ge_x0020_Proje_x0020_No2` | Ar-Ge Proje No2 | TK Proje Bitiş | LookupMulti | Hayır | hedef liste=TGB Projeleri, gösterilen alan=TK Proje Bitiş |
| 123 | `Ar_x002d_Ge_x0020_Proje_x0020_No4` | Ar-Ge Proje No4 | TK Proje Lokasyonu | LookupMulti | Hayır | hedef liste=TGB Projeleri, gösterilen alan=TK Proje Lokasyonu_x |
| 124 | `Proje_x0020_Teslimat_x0020_Say_x` | Proje Teslimat Say_x | Teslimat Sayısı | Lookup | Hayır | hedef liste=Teslimatlar, gösterilen alan=Proje Kodu |
| 125 | `ProjeDuy` | ProjeDuy | Proje Duyurusunu Gönder | WorkflowStatus | Hayır |  |
| 126 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x6` | Yürürlükteki_x6 | 2017'de tamamlanacak mı? (Protokol) | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=2017'de tamaml |
| 127 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x7` | Yürürlükteki_x7 | Protokol Temmuz hedefinde var mı? | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Bitiş Ayı |
| 128 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x8` | Yürürlükteki_x8 | Protokol Tamamlanma Ayı | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Tamamlanma Ayı |
| 129 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x9` | Yürürlükteki_x9 | Protokol Softtech Efor | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Protokol SoftTech B_ |
| 130 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x10` | Yürürlükteki_x10 | Protokol Onay? | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Protokol Onay? |
| 131 | `CR_x0020_Say_x0131_s_x0131_` | CR Sayısı | CR Sayısı | Lookup | Hayır | hedef liste=CR Listesi, gösterilen alan=Proje Kodu0 |
| 132 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x11` | Yürürlükteki_x11 | Protokol Minör CR Sınırı | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Minör CR S_x01 |
| 133 | `Ana_x0020_Uygulama_x0020_Kodu_x0` | Ana Uygulama Kodu_x0 | Ana Uygulama Adı | Lookup | Hayır | hedef liste=Uygulama Portföyü, gösterilen alan=Uygulama Adı |
| 134 | `FaturaKo` | FaturaKo | Workflow_ProjeKontrol | WorkflowStatus | Hayır |  |
| 135 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x12` | Yürürlükteki_x12 | Protokol Durum Kodu | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Durum Kodu (CT0 |
| 136 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x5` | Yürürlükteki_x5 | Created (Protokol) | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Created |
| 137 | `Proje_x0020_Y_x00f6_neticisi_x000` | Proje Yöneticisi_x000 | Proje Yöneticisi E-Posta (L) | Lookup | Hayır | hedef liste=Kişi Listesi, gösterilen alan=E-Posta |
| 138 | `Ba_x011f_l_x0131__x0020_Talep_x0` | Bağlı Talep_x0 | Bağlı Talep Sayısı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Kodu |
| 139 | `Ba_x011f_l_x0131__x0020_Talep_x01` | Bağlı Talep_x01 | Bağlı Talep: Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Adı |
| 140 | `Ba_x011f_l_x0131__x0020_Talep_x02` | Bağlı Talep_x02 | Bağlı Talep: Sorumlu Direktörlük | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir3 |
| 141 | `Ba_x011f_l_x0131__x0020_Talep_x03` | Bağlı Talep_x03 | Bağlı Talep: Sorumlu Dir. E-Posta | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir4 |
| 142 | `Ba_x011f_l_x0131__x0020_Talep_x04` | Bağlı Talep_x04 | Bağlı Talep: Sorumlu Direktör | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir5 |
| 143 | `Ba_x011f_l_x0131__x0020_Talep_x05` | Bağlı Talep_x05 | Bağlı Talep: MP Yılı (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı0 |
| 144 | `Ba_x011f_l_x0131__x0020_Talep_x06` | Bağlı Talep_x06 | Bağlı Talep: Portföy (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Portföy (BL_x0 |
| 145 | `Ba_x011f_l_x0131__x0020_Talep_x00` | Bağlı Talep_x00 | Bağlı Talep: Program (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Program (BL) |
| 146 | `Workflow` | Workflow | Workflow_KapanisiDuyur | WorkflowStatus | Hayır |  |
| 147 | `Ana_x0020_Sorumlu_x0020_Direkt_x0` | Ana Sorumlu Direkt_x0 | Ana Sorumlu Direktör | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktör/Birim_x00200 |
| 148 | `Ana_x0020_Sorumlu_x0020_Direkt_x1` | Ana Sorumlu Direkt_x1 | Yetkinlik Hattı Lideri | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Portföy Yöneti |
| 149 | `Ba_x011f_l_x0131__x0020_Talep_x07` | Bağlı Talep_x07 | Bağlı Talep: Kodu:2019 Tüm MP dahil mi? | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=2019 Tüm_x0020 |
| 150 | `Ba_x011f_l_x0131__x0020_Talep_x08` | Bağlı Talep_x08 | Bağlı Talep: Kodu:Talep Kapasite Kodu (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Kapasite Kodu_ |
| 151 | `Ana_x0020_Sorumlu_x0020_Direkt_x2` | Ana Sorumlu Direkt_x2 | Ana Sorumlu Direktörlük:SoftTech/BT | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=SoftTech/BT |
| 152 | `Ba_x011f_l_x0131__x0020_Talep_x09` | Bağlı Talep_x09 | Bağlı Talep: Kodu:Ürün Kodu&Adı (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Ürün Kodu_x002 |
| 153 | `Ana_x0020_Sorumlu_x0020_Direkt_x3` | Ana Sorumlu Direkt_x3 | Ana Sorumlu Direktörlük:GMY (T) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=GMY (T) |
| 154 | `FSE_x003a__x0020_2019_x0020_Kas_` | FSE: 2019 Kas_ | FSE: 2019 Kasım | Number | Hayır |  |
| 155 | `FSE_x003a__x0020_2019_x0020_Aral` | FSE: 2019 Aral | FSE: 2019 Aralık | Number | Hayır |  |
| 156 | `FSE_x003a__x0020_2020_x0020_Ocak` | FSE: 2020 Ocak | FSE: 2020 Ocak | Number | Hayır |  |
| 157 | `_x00dc_r_x00fc_n_x0020_Projesi_x` | Ürün Projesi_x | Ürün Projesi mi? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 158 | `FSE_x003a__x0020_2020_x0020__x01` | FSE: 2020 _x01 | FSE: 2020 Şubat | Number | Hayır |  |
| 159 | `SonFaturaAyi` | SonFaturaAyi | SonFaturaAyi | Calculated | Hayır | formula==SonFaturaAyi__ (sonuç: Text) |
| 160 | `FSE_x003a__x0020_2020_x0020_Mart` | FSE: 2020 Mart | FSE: 2020 Mart | Number | Hayır |  |
| 161 | `Anket_x0020_G_x00f6_nderilecek_x` | Anket Gönderilecek_x | Anket Gönderilecek Kullanıcılar | Note | Hayır |  |
| 162 | `FSE_x003a__x0020_2020_x0020_Nisa` | FSE: 2020 Nisa | FSE: 2020 Nisan | Number | Hayır |  |
| 163 | `Tahmini_x0020_Adam_x002f_G_x00fc` | Tahmini Adam/G_x00fc | Tahmini Çalışan Gün (Dış Proje) | Number | Hayır |  |
| 164 | `Tahmini_x0020_Adam_x002f_G_x00fc0` | Tahmini Adam/G_x00fc0 | Tahmini Çalışan Gün (Açıklama) | Note | Hayır |  |
| 165 | `_x00d6_ng_x00f6_r_x00fc_len_x0020` | Öngörülen_x0020 | Öngörülen Maliyet | Calculated | Hayır | formula==Tahmini Adam/G_x00fc*Baz Alınan A_x (sonuç: Text) |
| 166 | `Tahmini_x0020_Adam_x002f_G_x00fc1` | Tahmini Adam/G_x00fc1 | Tahmini Çalışan Gün (DışProje) (BL) | Number | Hayır |  |
| 167 | `Tahmini_x0020_Adam_x002f_G_x00fc2` | Tahmini Adam/G_x00fc2 | Tahmini Çalışan Gün (Açıklama) (BL) | Note | Hayır |  |
| 168 | `Baz_x0020_Al_x0131_nan_x0020_A_x` | Baz Alınan A_x | Baz Alınan ÇG Maliyeti | Number | Hayır |  |
| 169 | `Baz_x0020_Al_x0131_nan_x0020_A_x0` | Baz Alınan A_x0 | Baz Alınan ÇG Maliyeti (BL) | Number | Hayır |  |
| 170 | `FSE_x003a__x0020_2020_x0020_May_` | FSE: 2020 May_ | FSE: 2020 Mayıs | Number | Hayır |  |
| 171 | `Proje_x0020_Kapan_x0131__x015f__` | Proje Kapanış_ | Proje Kapanış Açıklaması | Note | Hayır |  |
| 172 | `FSE_x003a__x0020_2020_x0020_Hazi` | FSE: 2020 Hazi | FSE: 2020 Haziran | Number | Hayır |  |
| 173 | `FSE_x003a__x0020_2020_x0020_Temm` | FSE: 2020 Temm | FSE: 2020 Temmuz | Number | Hayır |  |
| 174 | `FSE_x003a__x0020_2020_x0020_A_x0` | FSE: 2020 A_x0 | FSE: 2020 Ağustos | Number | Hayır |  |
| 175 | `D_x0131__x015f__x0020_Proje_x0020` | Dış Proje_x0020 | Dış Proje Kodu | Calculated | Hayır | formula==IF(Müşteri<>"KMB",Title&" - "&Proje Adı,"") (sonuç: Text) |
| 176 | `FSE_x003a__x0020_2020_x0020_Eyl_` | FSE: 2020 Eyl_ | FSE: 2020 Eylül | Number | Hayır |  |
| 177 | `Talep_x0020_Kodu_x0020__x0028_WT` | Talep Kodu (WT | Talep Kodu (WT) | Text | Hayır | max=255 |
| 178 | `Program_x0020__x0028_WT_x0029_` | Program (WT) | Program (WT) | Text | Hayır | max=255 |
| 179 | `FSE_x003a__x0020_2020_x0020_Ekim` | FSE: 2020 Ekim | FSE: 2020 Ekim | Number | Hayır |  |
| 180 | `FSE_x003a__x0020_2020_x0020_Kas_` | FSE: 2020 Kas_ | FSE: 2020 Kasım | Number | Hayır |  |
| 181 | `FSE_x003a__x0020_2020_x0020_Aral` | FSE: 2020 Aral | FSE: 2020 Aralık | Number | Hayır |  |
| 182 | `FSE_x003a__x0020_2021_x0020_Ocak` | FSE: 2021 Ocak | FSE: 2021 Ocak | Number | Hayır |  |
| 183 | `FSE_x003a__x0020_2021_x0020__x01` | FSE: 2021 _x01 | FSE: 2021 Şubat | Number | Hayır |  |
| 184 | `FSE_x003a__x0020_2021_x0020_Mart` | FSE: 2021 Mart | FSE: 2021 Mart | Number | Hayır |  |
| 185 | `FSE_x003a__x0020_2021_x0020_Nisa` | FSE: 2021 Nisa | FSE: 2021 Nisan | Number | Hayır |  |
| 186 | `Yeni_x0020__x00fc_r_x00fc_n_x002` | Yeni ürün_x002 | Yeni ürün, hizmet ve girişimleri artırıyor mu? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 187 | `Platform_x0020_yaz_x0131_l_x0131` | Platform yazıl_x0131 | Platform yazılımlarını artırmaya hizmet ediyor mu? Plateau ile yazılım yapılıyor mu? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 188 | `_x00dc_r_x00fc_nlerin_x0020_olgu` | Ürünlerin olgu | Ürünlerin olgunluğunu artırıyor mu? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 189 | `M_x00fc__x015f_teri_x0020_say_x0` | Müşteri say_x0 | Müşteri sayısını artırıyor mu? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 190 | `Yeni_x0020_pazarlara_x0028__x00d` | Yeni pazarlara(_x00d | Yeni pazarlara(Ülke\Bölge olarak) açılma hedefi bulunuyor mu? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 191 | `_x00dc_st_x0020_y_x00f6_netim_x0` | Üst yönetim_x0 | Üst yönetim tarafından takip ediliyor mu? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 192 | `HizmetGirisimAciklama` | HizmetGirisimAciklama | HizmetGirisimAciklama | Note | Hayır |  |
| 193 | `PlatformAciklama` | PlatformAciklama | PlatformAciklama | Note | Hayır |  |
| 194 | `OlgunlukAciklama` | OlgunlukAciklama | OlgunlukAciklama | Note | Hayır |  |
| 195 | `MusteriSayisiAciklama` | MusteriSayisiAciklama | MusteriSayisiAciklama | Note | Hayır |  |
| 196 | `YeniPazarAciklama` | YeniPazarAciklama | YeniPazarAciklama | Note | Hayır |  |
| 197 | `UstYonetimAciklama` | UstYonetimAciklama | UstYonetimAciklama | Note | Hayır |  |
| 198 | `StratejiBasliklari` | StratejiBasliklari | StratejiBasliklari | Calculated | Hayır | formula==Yeni ürün_x002&Platform yazıl_x0131&Ürünlerin olgu&Müşteri say_x0&Üst yönetim_x0&Yeni pazarlara(_x00d (sonuç: Text) |
| 199 | `StratejiBasliklari_old` | StratejiBasliklari_old | StratejiBasliklari_old | Text | Hayır | max=255 |
| 200 | `StratejiBasliklariNew` | StratejiBasliklariNew | StratejiBasliklari_new | Text | Hayır | max=255 |
| 201 | `FSE_x003a__x0020_2021_x0020_May_` | FSE: 2021 May_ | FSE: 2021 Mayıs | Number | Hayır |  |
| 202 | `YasamSuresi` | YasamSuresi | YasamSuresi | Calculated | Hayır | formula==TODAY()-MP Baseline Ba_x015f (sonuç: Number) |
| 203 | `FSE_x003a__x0020_2021_x0020_Hazi` | FSE: 2021 Hazi | FSE: 2021 Haziran | Number | Hayır |  |
| 204 | `FSE_x003a__x0020_2021_x0020_Temm` | FSE: 2021 Temm | FSE: 2021 Temmuz | Number | Hayır |  |
| 205 | `Ba_x011f_l_x0131__x0020_Talep_x010` | Bağlı Talep_x010 | Bağlı Talep: Kodu:Talep Sahibi Bölüm (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Sahibi B_x00f6 |
| 206 | `FSE_x003a__x0020_2021_x0020_A_x0` | FSE: 2021 A_x0 | FSE: 2021 Ağustos | Number | Hayır |  |
| 207 | `FSE_x003a__x0020_2021_x0020_Eyl_` | FSE: 2021 Eyl_ | FSE: 2021 Eylül | Number | Hayır |  |
| 208 | `FSE_x003a__x0020_2021_x0020_Ekim` | FSE: 2021 Ekim | FSE: 2021 Ekim | Number | Hayır |  |
| 209 | `FSE_x003a__x0020_2021_x0020_Kas_` | FSE: 2021 Kas_ | FSE: 2021 Kasım | Number | Hayır |  |
| 210 | `FSE_x003a__x0020_2021_x0020_Aral` | FSE: 2021 Aral | FSE: 2021 Aralık | Number | Hayır |  |
| 211 | `FSE_x003a__x0020_2022_x0020_Ocak` | FSE: 2022 Ocak | FSE: 2022 Ocak | Number | Hayır |  |
| 212 | `_x015e_irket_x0020_i_x00e7_in_x0` | Şirket için_x0 | Şirket için finansal öncelikli proje mi? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 213 | `FSE_x003a__x0020_2022_x0020__x01` | FSE: 2022 _x01 | FSE: 2022 Şubat | Number | Hayır |  |
| 214 | `Ana_x0020_Uygulama_x0020_Ad_x013` | Ana Uygulama Ad_x013 | Ana Uygulama Adı (WT) | Text | Hayır | max=255 |
| 215 | `Ana_x0020_Uygulama_x0020_Kodu_x00` | Ana Uygulama Kodu_x00 | Ana Uygulama Kodu (WT) | Text | Hayır | max=255 |
| 216 | `Proje_x0020_Sahibi_x0020_B_x00f60` | Proje Sahibi B_x00f60 | Proje Sahibi Bölüm (WT) | Text | Hayır | max=255 |
| 217 | `FSE_x003a__x0020_2022_x0020_Mart` | FSE: 2022 Mart | FSE: 2022 Mart | Number | Hayır |  |
| 218 | `Proje_x0020_Tamamlanma_x0020_Tar` | Proje Tamamlanma Tar | Proje Tamamlanma Tarihi (Kontrol) | DateTime | Hayır | format=DateOnly |
| 219 | `Proje_x0020__x0130_ptal_x0020_Ta` | Proje İptal Ta | Proje İptal Tarihi (Kontrol) | DateTime | Hayır | format=DateOnly |
| 220 | `FSE_x003a__x0020_2022_x0020_Nisa` | FSE: 2022 Nisa | FSE: 2022 Nisan | Number | Hayır |  |
| 221 | `FSE_x003a__x0020_2022_x0020_May_` | FSE: 2022 May_ | FSE: 2022 Mayıs | Number | Hayır |  |
| 222 | `FSE_x003a__x0020_2022_x0020_Hazi` | FSE: 2022 Hazi | FSE: 2022 Haziran | Number | Hayır |  |
| 223 | `FSE_x003a__x0020_2022_x0020_Temm` | FSE: 2022 Temm | FSE: 2022 Temmuz | Number | Hayır |  |
| 224 | `FSE_x003a__x0020_2022_x0020_A_x0` | FSE: 2022 A_x0 | FSE: 2022 Ağustos | Number | Hayır |  |
| 225 | `Fast_x0020_Track_x0020_Proje_x00` | Fast Track Proje_x00 | Fast Track Proje mi? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 226 | `YHL_x0028_WT_x0029_` | YHL(WT) | YHL(WT) | Text | Hayır | max=255 |
| 227 | `Ana_x0020_Sorumlu_x0020_Direkt_x4` | Ana Sorumlu Direkt_x4 | Ana Sorumlu Direktörlük:E-Posta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=E-posta |
| 228 | `FSE_x003a__x0020_2022_x0020_Eyl_` | FSE: 2022 Eyl_ | FSE: 2022 Eylül | Number | Hayır |  |
| 229 | `FSE_x003a__x0020_2022_x0020_Ekim` | FSE: 2022 Ekim | FSE: 2022 Ekim | Number | Hayır |  |
| 230 | `FSE_x003a__x0020_2022_x0020_Kas_` | FSE: 2022 Kas_ | FSE: 2022 Kasım | Number | Hayır |  |
| 231 | `FSE_x003a__x0020_2022_x0020_Aral` | FSE: 2022 Aral | FSE: 2022 Aralık | Number | Hayır |  |
| 232 | `FSE_x003a__x0020_SonAy` | FSE: SonAy | FSE: SonAy | Number | Hayır |  |
| 233 | `FSE_x003a__x0020_ToplamOnceki` | FSE: ToplamOnceki | FSE: ToplamOnceki | Number | Hayır |  |
| 234 | `FSE_x003a__x0020_SonUcAyOrtalama` | FSE: SonUcAyOrtalama | FSE: SonUcAyOrtalama | Number | Hayır |  |
| 235 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x13` | Yürürlükteki_x13 | Yürürlükteki Protokol (WT) | Text | Hayır | max=255 |
| 236 | `ortalamaTMP` | ortalamaTMP | ortalamaTMP | Calculated | Hayır | formula==AVERAGE(FSE: 2022 Aral,FSE: 2022 Kas_,FSE: 2022 Ekim) (sonuç: Text) |
| 237 | `yururluktekiprotokolTEMP` | yururluktekiprotokolTEMP | yururluktekiprotokolTEMP | Text | Hayır | max=255 |
| 238 | `SonFaturaAyi__` | SonFaturaAyi__ | SonFaturaAyi__ | Text | Hayır |  |
| 239 | `Yeni_x0020__x00fc_r_x00fc_n_x0020` | Yeni ürün_x0020 | Yeni ürün, uygulama geliştiriliyor mu, yeni teknoloji kullanılıyor mu? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 240 | `Yeni_x0020__x00fc_r_x00fc_n_x0021` | Yeni ürün_x0021 | Yeni ürün, uygulama geliştiriliyor ve/veya yeni teknoloji kullanılıyorsa açıklama giriniz. | Note | Hayır |  |
| 241 | `Kalan_x0020_Ay_x0020__x0028_WN_x` | Kalan Ay (WN_x | Kalan Ay (WN) | Number | Hayır |  |
| 242 | `Ar_x002d_Ge_x0020_Program_x0131_` | Ar-Ge Programı | Ar-Ge Programı Kodu (WT) | Text | Hayır | max=255 |
| 243 | `_x0130_stisna_x0020_Edilme_x0020` | İstisna Edilme_x0020 | İstisna Edilme Başlangıç Tarihi (WT) | DateTime | Hayır | format=DateOnly |
| 244 | `Projenin_x0020_Ba_x011f_l_x0131_` | Projenin Bağlı | Projenin Bağlı Olduğu Önceki Ar-Ge Programı Kodu (WT) | Text | Hayır | max=255 |
| 245 | `Ba_x011f_l_x0131__x0020_Oldu_x01` | Bağlı Oldu_x01 | Bağlı Olduğu Ar-Ge Programı Lokasyonu (WT) | Text | Hayır | max=255 |
| 246 | `Ar_x002d_Ge_x0020_Program_x0131_0` | Ar-Ge Programı0 | Ar-Ge Programı Adı (WT) | Text | Hayır | max=255 |
| 247 | `Ar_x002d_Ge_x0020_Program_x0131_1` | Ar-Ge Programı1 | Ar-Ge Programı Durumu (WT) | Text | Hayır | max=255 |
| 248 | `Ar_x002d_Ge_x0020_Program_x0131_2` | Ar-Ge Programı2 | Ar-Ge Programı Başlangıç Tarihi (WT) | DateTime | Hayır | format=DateOnly |
| 249 | `Ar_x002d_Ge_x0020_Program_x0131_3` | Ar-Ge Programı3 | Ar-Ge Programı Bitiş Tarihi (WT) | DateTime | Hayır | format=DateOnly |
| 250 | `Ar_x002d_Ge_x0020_Personeli_x002` | Ar-Ge Personeli_x002 | Ar-Ge Personeli Sayısı (WT) | Text | Hayır | max=255 |
| 251 | `Ar_x002d_Ge_x0020_Program_x0131_4` | Ar-Ge Programı4 | Ar-Ge Programı Bağlantılı Jira Projeleri (WT) | Text | Hayır | max=255 |
| 252 | `Null_x002d_Date` | Null-Date | Null-Date | DateTime | Hayır | format=DateOnly |
| 253 | `_x0028_O_x0029_Yeni_x0020__x00fc` | (O)Yeni _x00fc | (O)Yeni ürün, uygulama geliştiriliyor mu, yeni teknoloji kullanılıyor mu? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 254 | `_x0028_O_x0029_Yeni_x0020__x00fc0` | (O)Yeni _x00fc0 | (O)Yeni ürün, uygulama geliştiriliyor ve/veya yeni teknoloji kullanılıyorsa açıklama giriniz. | Note | Hayır |  |
| 255 | `Ana_x0020_Sorumlu_x0020_Direkt_x5` | Ana Sorumlu Direkt_x5 | Ana Sorumlu Direktörlük (WT) | Text | Hayır | max=255 |
| 256 | `Proje_x0020_Dosya_x0020_Kaynakla` | Proje Dosya Kaynakla | Proje Dosya Kaynakları | Note | Hayır |  |
| 257 | `Aktif_x0020_Proje` | Aktif Proje | Aktif Proje | Calculated | Hayır | formula==IF(OR(Durum<>"Tamamlandı",Durum<>"İptal"),Title&" - "&Proje Adı,"") (sonuç: Text) |
| 258 | `Ba_x011f_l_x0131__x0020_Talep_x011` | Bağlı Talep_x011 | Bağlı Talep: Kodu:Master Plan Yılı (WF) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı1 |
| 259 | `Ba_x011f_l_x0131__x0020_Talep_x012` | Bağlı Talep_x012 | Bağlı Talep: Kodu:Proje Program Adı (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Program Ad_x01 |
| 260 | `Proje_x0020_Hedef_x0020_Kapan_x0` | Proje Hedef Kapan_x0 | Proje Hedef Kapanış Tarihi | Calculated | Hayır | formula==(Bitiş (Plan_x0+45) (sonuç: DateTime) |
| 261 | `Ba_x011f_l_x0131__x0020_Talep_x013` | Bağlı Talep_x013 | Bağlı Talep: Kodu:Proje Kodu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Kodu (W_ |
| 262 | `Proje_x0020_Y_x00f6_neticisi_x001` | Proje Yöneticisi_x001 | Proje Yöneticisi E-Posta (WT) | Text | Hayır | max=255 |
| 263 | `Denetim` | Denetim | Denetim | Choice | Hayır | mode=Dropdown Seçenekler: Sermaye |
| 264 | `ID` | ID | ID | Counter | Hayır |  |
| 265 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 266 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 267 | `Created` | Created | Created | DateTime | Hayır |  |
| 268 | `Author` | Author | Created By | User | Hayır |  |
| 269 | `Editor` | Editor | Modified By | User | Hayır |  |
| 270 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 271 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 272 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 273 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 274 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 275 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 276 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 277 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 278 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 279 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 280 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 281 | `Order` | Order | Order | Number | Hayır | Gizli |
| 282 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 283 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 284 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 285 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 286 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 287 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 288 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 289 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 290 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 291 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 292 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 293 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 294 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 295 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 296 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 297 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 298 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 299 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 300 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 301 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 302 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 303 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 304 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 305 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 306 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 307 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 308 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 309 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 310 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 311 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 312 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 313 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 314 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 315 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Büyüklük` (Choice, Dropdown):
  - 1-2 Ay
  - 2-4 Ay
  - 4-8 Ay
  - >8 Ay
- `Bütçe` (Choice, Dropdown):
  - 40-100 ag
  - 101-300 ag
  - 301-600 ag
  - >600 ag
- `Proje Yönetim Tipi` (Choice, RadioButtons):
  - A
  - B
  - C
  - D
- `Durum (PY)` (Choice, Dropdown):
  - Başlamadı
  - Planlama
  - Yetkili Onayı: Yürütme
  - Yetkili Onayı: Tamamlandı
  - Yetkili Onayı: Askıda
  - Yetkili Onayı: İptal
- `Durum` (Choice, RadioButtons):
  - Başlamadı
  - Planlama
  - Yürütme
  - Tamamlandı
  - Askıda
  - İptal
  - Otomatik Açılış
- `Yönetim Modeli` (Choice, Dropdown):
  - WATERFALL
  - AGILE
  - FAST SPEED
  - KANBAN
  - BELİRLENMEDİ
- `Projenin Ağırlıklı Lokasyonu (Ar-Ge)` (MultiChoice, checkbox/multi):
  - Hacettepe TK
  - İTÜ TK
  - TUTOM
  - TUTOM AGM
  - Garage
  - VYB
  - Kule
  - Kıbrıs Teknokent
- `Ar-Ge Durum` (Choice, Dropdown):
  - AGM Projesi
  - Teknokent Projesi
  - İstisna Dışı
- `Yetkili İşlemi` (Choice, Dropdown):
  - OK
  - Onay Bekliyor
  - Onay Talebi İletildi
- `PDK Kritik Konu` (Choice, Dropdown):
  - Var
  - Yok
- `DuyuruYapilacakmi` (Choice, Dropdown):
  - Yapılmayacak
  - Yapılacak
  - Yapıldı
- `Ürün Projesi mi?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Yeni ürün, hizmet ve girişimleri artırıyor mu?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Platform yazılımlarını artırmaya hizmet ediyor mu? Plateau ile yazılım yapılıyor mu?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Ürünlerin olgunluğunu artırıyor mu?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Müşteri sayısını artırıyor mu?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Yeni pazarlara(Ülke\Bölge olarak) açılma hedefi bulunuyor mu?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Üst yönetim tarafından takip ediliyor mu?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Şirket için finansal öncelikli proje mi?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Fast Track Proje mi?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Yeni ürün, uygulama geliştiriliyor mu, yeni teknoloji kullanılıyor mu?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `(O)Yeni ürün, uygulama geliştiriliyor mu, yeni teknoloji kullanılıyor mu?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Denetim` (Choice, Dropdown):
  - Sermaye

---

<a id="liste-20"></a>
## 20. Protokol Listesi

- **Entity type:** ProtokolListesi1List
- **GUID:** 4e5a5b02-f2a0-4e89-979d-4d71314196bf
- **URL:** http://pys.softtech/kby/Lists/ProtokolListesi1
- **Kayıt sayısı:** 3067
- **Alan sayısı:** 121

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Proje_x0020_Kodu0` | Proje Kodu0 | Proje Kodu | Lookup | Evet | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 2 | `Bir_x0020__x00d6_nceki_x0020_Pro` | Bir Önceki Pro | Bir Önceki Protokol | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=LinkTitleNoMenu |
| 3 | `Tip` | Tip | Tip | Choice | Evet | mode=Dropdown Seçenekler: KP; PP; DP; AK; AP; AD; BP; BD; BA; BC; EG; ED; SP; SD |
| 4 | `Title` | Title | Protokol | Text | Evet | max=255 |
| 5 | `Haz_x0131_rlayan` | Hazırlayan | Hazırlayan | Lookup | Evet | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 6 | `Durum0` | Durum0 | Durum | Choice | Evet | mode=Dropdown Seçenekler: 10 - [PY] - Protokol hazırlanıyor; 11 - [PY] - Hatalı/Eksik Bilgi; 12 - [PY] - Kontrole gönder; 23 - [Ar-Ge] - Ar-Ge Onayı Bekleniyor; 24 - [Ar-Ge] - Ar-Ge Tarafından Onaylandı; 25 - [Ar-Ge] - Hatalı/Eksik Bilgi; 30 - [PYS] - Doküman kontrol; 31 - [PYS] - Hatalı/Eksik Bilgi; 32 - [PYS] - PDF çıktısı alınabilir; 33 - [PYS] - PDF çıktısı alınabilir; 34 - [PYS] - PDF çıktısı alındı; 40 - [KMB] - KMB onayı bekleniyor; 41 - [KMB] - Hatalı/Eksik Bilgi; 42 - [KMB] - KMB tarafından onaylandı; 45 - [BT] - BT QA onayı bekleniyor; 46 - [BT] - Hatalı/Eksik Bilgi; 47 - [BT] - BT QA tarafından onaylandı; 50 - [PYS] - Protokol onaylandı; 51 - [PYS] - Baseline alındı; 60 - [SÖZ] - Baseline alındı; 61 - [SÖZ] - Sözleşme şekil kontrol; 62 - [SÖZ] - Sinerji yazısı yazıldı; 63 - [SÖZ] - Sinerji onayı geldi; 64 - [SÖZ] - Dökümü alındı; 65 - [SÖZ] - İmzada; 66 - [SÖZ] - KMB imzasına gönderildi; 67 - [SÖZ] - KMB imzasından geldi; 68 - [SÖZ] - Arşivlendi; 70 - [YM] - YM onayı bekleniyor; 71 - [YM] - Hatalı/Eksik Bilgi; 72 - [YM] - YM tarafından onaylandı; 80 - [PYS] - Protokol onaylandı; 81 - [YM] - Baseline alındı |
| 7 | `Ba_x015f_lang_x0131__x00e7__x002` | Başlangıç_x002 | Başlangıç | DateTime | Evet | format=DateOnly |
| 8 | `Biti_x015f__x0020__x0028_Protoko` | Bitiş (Protoko | Bitiş | DateTime | Evet | format=DateOnly |
| 9 | `Protokol_x0020_SoftTech_x0020_B_` | Protokol SoftTech B_ | Softtech Bütçesi | Number | Hayır |  |
| 10 | `Banka_x0020_B_x00fc_t_x00e7_esi0` | Banka Bütçesi0 | Banka Bütçesi | Number | Hayır |  |
| 11 | `D_x0131__x015f__x0020_Firma_x002` | Dış Firma_x002 | Dış Firma Bütçesi | Number | Hayır |  |
| 12 | `Toplam_x0020_B_x00fc_t_x00e7_e` | Toplam Bütçe | Toplam Bütçe | Calculated | Hayır | formula==Protokol SoftTech B_+Banka Bütçesi0+Dış Firma_x002 (sonuç: Number) |
| 13 | `Tavan_x0020_B_x00fc_t_x00e7_e_x0` | Tavan Bütçe_x0 | Tavan Bütçe Belirleme Şekli | Choice | Evet | mode=Dropdown Seçenekler: Kapsam Belirleme; Planlama Sonrası; İş Analizi Sonrası |
| 14 | `Tavan_x0020_B_x00fc_t_x00e7_e_x00` | Tavan Bütçe_x00 | Tavan Bütçe Marjı | Number | Evet |  |
| 15 | `Etkiledi_x011f_i_x0020_Projeler` | Etkilediği Projeler | Etkileşimdeki Projeler | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 16 | `Etkile_x015f_imdeki_x0020_Projel` | Etkileşimdeki Projel | Etkileşimdeki Projeler - Etki Detayı | Note | Evet |  |
| 17 | `Kontrol_x0020_Listesi` | Kontrol Listesi | Kontrol Listesi | Calculated | Hayır | formula=="http://pys.softtech/kby/SitePages/Protokol%20Kontrol%20Listeleri/Kontrol-"&Tip&".aspx" (sonuç: Text) |
| 18 | `A_x00e7__x0131_klama` | Açıklama | Protokol Özet Tarihçe | Note | Hayır |  |
| 19 | `KMB_x0020_Not` | KMB Not | Hata Notu | Note | Hayır |  |
| 20 | `KMB_x0020_De_x011f_erlendirme_x0` | KMB Değerlendirme_x0 | KMB Değerlendirme Tarihi | DateTime | Hayır | format=DateOnly |
| 21 | `Onay_x0020_Tarihi` | Onay Tarihi | Onay Tarihi | DateTime | Hayır | format=DateOnly |
| 22 | `_x0032_017_x0027_de_x0020_tamaml` | 2017'de tamaml | 2017'de tamamlanacak mı? | Calculated | Hayır | formula==IF(TEXT(Bitiş (Protoko,"yyyy")="2017","Evet","Hayır") (sonuç: Text) |
| 23 | `Biti_x015f__x0020_Ay_x0131_` | Bitiş Ayı | Temmuz hedefinde var mı? | Calculated | Hayır | formula==IF(TEXT(Bitiş (Protoko,"m")="7","Evet","Hayır") (sonuç: Text) |
| 24 | `Tamamlanma_x0020_Ay_x0131_` | Tamamlanma Ayı | Tamamlanma Ayı | Calculated | Hayır | formula==TEXT(Bitiş (Protoko,"yyyy")&TEXT(Bitiş (Protoko,"mm") (sonuç: Text) |
| 25 | `Protokol_x0020_Onay_x003f_` | Protokol Onay? | Protokol Onay? | Calculated | Hayır | formula==IF(OR(LEFT(Durum0,1)="5",LEFT(Durum0,1)="6",LEFT(Durum0,1)="8"),"Evet","Hayır") (sonuç: Text) |
| 26 | `Proje_x0020_Tipi` | Proje Tipi | Proje Yönetim Modeli | Calculated | Hayır | formula==IF(LEFT(Tip,1)="A","Çevik",IF(LEFT(Tip,1)="E","Ek Geliştirme","Çağlayan")) (sonuç: Text) |
| 27 | `Tip_x0020__x0028_C_x0029_` | Tip (C) | Tip (C) | Calculated | Hayır | formula==Tip (sonuç: Text) |
| 28 | `Durum_x0020_Kodu_x0020__x0028_CT0` | Durum Kodu (CT0 | Durum Kodu (CT) | Calculated | Hayır | formula==LEFT(Durum0,2) (sonuç: Text) |
| 29 | `Min_x00f6_r_x0020_CR_x0020_S_x01` | Minör CR S_x01 | Minör CR Sınırı (CT) | Calculated | Hayır | formula==Minör CR S_x010&"" (sonuç: Text) |
| 30 | `Min_x00f6_r_x0020_CR_x0020_S_x010` | Minör CR S_x010 | Minör CR Sınırı (CN) | Calculated | Hayır | formula==ROUNDUP(Toplam Efor (P/1000*5,0) (sonuç: Number) |
| 31 | `Hata_x0020_Say_x0131_s_x0131_` | Hata Sayısı | Hata Sayısı | Number | Hayır |  |
| 32 | `Yetki_x0020_Kodu_x0020__x0028_W_` | Yetki Kodu (W_ | Yetki Kodu (W) | Text | Hayır | max=255 |
| 33 | `Protokol_x0020_Dok_x00fc_man_x01` | Protokol Doküman_x01 | Protokol Dokümanı | Lookup | Hayır | hedef liste=Protokol Kütüphanesi, gösterilen alan=Title |
| 34 | `Toplam_x0020_S_x00fc_re` | Toplam Süre | Toplam Süre (Gün) (CN) | Calculated | Hayır | formula==Bitiş (Protoko-Başlangıç_x002 (sonuç: Number) |
| 35 | `Softtech_x0020_Ayl_x0131_k_x0020` | Softtech Aylık_x0020 | Softtech Günlük Ort. Bütçe (CN) | Calculated | Hayır | formula==Protokol SoftTech B_/(Bitiş (Protoko-Başlangıç_x002) (sonuç: Number) |
| 36 | `Toplam_x0020_Efor_x0020__x0028_P` | Toplam Efor (P | Toplam Bütçe (WN) | Number | Evet |  |
| 37 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 38 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 39 | `LinkTitleNoMenu` | LinkTitleNoMenu | Protokol | Computed | Hayır |  |
| 40 | `LinkTitle` | LinkTitle | Protokol | Computed | Hayır |  |
| 41 | `LinkTitle2` | LinkTitle2 | Protokol | Computed | Hayır | Gizli |
| 42 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 43 | `Kay_x0131_tl_x0131__x0020_CR_x00` | Kayıtlı CR_x00 | Kayıtlı CR Sayısı | Lookup | Hayır | hedef liste=CR Listesi, gösterilen alan=Ait Olduğu De_0 |
| 44 | `Proje_x0020_Kodu_x003a_Proje_x00` | Proje Kodu:Proje_x00 | Proje Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 45 | `Proje_x0020_Kodu_x003a_Durum_x00` | Proje Kodu:Durum_x00 | Proje Durumu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 46 | `Ait_x0020_Oldu_x011f_u_x0020_Pro` | Ait Olduğu Pro | Ait Olduğu Proje | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Yürürlükteki_x |
| 47 | `Bir_x0020__x00d6_nceki_x0020_Pro0` | Bir Önceki Pro0 | Bir Önceki Protokol Tipi | Lookup | Hayır | hedef liste=Protokol Listesi, gösterilen alan=Tip (C) |
| 48 | `Protokol0` | Protokol0 | Protokol-Workflow | WorkflowStatus | Hayır |  |
| 49 | `Proje_x0020_Kodu_x003a_Proje_x000` | Proje Kodu:Proje_x000 | Proje Yöneticisi | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 50 | `Protokol_x0020_Ak_x0131__x015f__0` | Protokol Akış_0 | Protokol Akışı | Calculated | Hayır | formula==IF(LEFT(Tip,1)="B","BT-PYO",IF(LEFT(Tip,1)="S","DIŞ PROJE","KMB")) (sonuç: Text) |
| 51 | `PDF_x0020__x015e_ablon` | PDF Şablon | PDF Şablon | Text | Hayır | max=255 |
| 52 | `Protokol` | Protokol | Protokol Kopyala | WorkflowStatus | Hayır |  |
| 53 | `Kontrol_x0020_Eden` | Kontrol Eden | Kontrol Eden | Text | Hayır | max=255 |
| 54 | `Etkile_x015f_imdeki_x0020_Projel0` | Etkileşimdeki Projel0 | Etkileşimdeki Projeler (WT) | Text | Hayır | max=255 |
| 55 | `CR_x0020_Say_x0131_s_x0131__x002` | CR Sayısı_x002 | CR Sayısı (WT) | Text | Hayır | max=255 |
| 56 | `PDF` | PDF | Protokol Dokümanı (Yeni) | Text | Hayır | max=255 |
| 57 | `Protokol_x0020__x0028_WT_x0029_` | Protokol (WT) | Protokol (WT) | Text | Hayır | max=255 |
| 58 | `Ar_x002d_Ge_x0020_Notu` | Ar-Ge Notu | Ar-Ge Notu | Note | Hayır |  |
| 59 | `Null_x002d_Date` | Null-Date | Null-Date | DateTime | Hayır | format=DateOnly |
| 60 | `Proje_x0020_Kodu_x003a_Ana_x0020` | Proje Kodu:Ana_x0020 | Proje Kodu:Ana Uygulama Adı (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Uygulama Ad_x013 |
| 61 | `Proje_x0020_Kodu_x003a_Ana_x00200` | Proje Kodu:Ana_x00200 | Proje Kodu:Ana Uygulama Kodu (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Uygulama Kodu_x00 |
| 62 | `Proje_x0020_Kodu_x003a_YHL_x0028` | Proje Kodu:YHL_x0028 | Proje Kodu:YHL(WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=YHL(WT) |
| 63 | `Proje_x0020_Kodu_x003a_Talep_x00` | Proje Kodu:Talep_x00 | Proje Kodu:Talep Kodu (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Talep Kodu (WT |
| 64 | `Onayl_x0131__x0020_KMK_x0020_G_x` | Onaylı KMK G_x | Onaylı KMK Gündemi | Boolean | Hayır |  |
| 65 | `Proje_x0020_Kodu_x003a_Biti_x015` | Proje Kodu:Biti_x015 | Proje Kodu:Bitiş (Protokol) (WD) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Bitiş Tarihi _ |
| 66 | `Proje_x0020_Kodu_x003a_Biti_x0150` | Proje Kodu:Biti_x0150 | Proje Kodu:Bitiş Protokol-Plan (WN) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Bitiş Protokol_x002d |
| 67 | `Proje_x0020_Kodu_x003a_Biti_x0151` | Proje Kodu:Biti_x0151 | Proje Kodu:Bitiş (Plan/Gerçek) (BL) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Bitiş (Plan_x0 |
| 68 | `Proje_x0020_Kodu_x003a_Y_x00fc_r` | Proje Kodu:Yür | Proje Kodu:Yürürlükteki Protokol (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Yürürlükteki_x13 |
| 69 | `_x0130_mha_x0020_Edildi_x0020_mi` | İmha Edildi mi | İmha Edildi mi? | Boolean | Hayır |  |
| 70 | `ID` | ID | ID | Counter | Hayır |  |
| 71 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 72 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 73 | `Created` | Created | Created | DateTime | Hayır |  |
| 74 | `Author` | Author | Created By | User | Hayır |  |
| 75 | `Editor` | Editor | Modified By | User | Hayır |  |
| 76 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 77 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 78 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 79 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 80 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 81 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 82 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 83 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 84 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 85 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 86 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 87 | `Order` | Order | Order | Number | Hayır | Gizli |
| 88 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 89 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 90 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 91 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 92 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 93 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 94 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 95 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 96 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 97 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 98 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 99 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 100 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 101 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 102 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 103 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 104 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 105 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 106 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 107 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 108 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 109 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 110 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 111 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 112 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 113 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 114 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 115 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 116 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 117 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 118 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 119 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 120 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 121 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Tip` (Choice, Dropdown):
  - KP
  - PP
  - DP
  - AK
  - AP
  - AD
  - BP
  - BD
  - BA
  - BC
  - EG
  - ED
  - SP
  - SD
- `Durum` (Choice, Dropdown):
  - 10 - [PY] - Protokol hazırlanıyor
  - 11 - [PY] - Hatalı/Eksik Bilgi
  - 12 - [PY] - Kontrole gönder
  - 23 - [Ar-Ge] - Ar-Ge Onayı Bekleniyor
  - 24 - [Ar-Ge] - Ar-Ge Tarafından Onaylandı
  - 25 - [Ar-Ge] - Hatalı/Eksik Bilgi
  - 30 - [PYS] - Doküman kontrol
  - 31 - [PYS] - Hatalı/Eksik Bilgi
  - 32 - [PYS] - PDF çıktısı alınabilir
  - 33 - [PYS] - PDF çıktısı alınabilir
  - 34 - [PYS] - PDF çıktısı alındı
  - 40 - [KMB] - KMB onayı bekleniyor
  - 41 - [KMB] - Hatalı/Eksik Bilgi
  - 42 - [KMB] - KMB tarafından onaylandı
  - 45 - [BT] - BT QA onayı bekleniyor
  - 46 - [BT] - Hatalı/Eksik Bilgi
  - 47 - [BT] - BT QA tarafından onaylandı
  - 50 - [PYS] - Protokol onaylandı
  - 51 - [PYS] - Baseline alındı
  - 60 - [SÖZ] - Baseline alındı
  - 61 - [SÖZ] - Sözleşme şekil kontrol
  - 62 - [SÖZ] - Sinerji yazısı yazıldı
  - 63 - [SÖZ] - Sinerji onayı geldi
  - 64 - [SÖZ] - Dökümü alındı
  - 65 - [SÖZ] - İmzada
  - 66 - [SÖZ] - KMB imzasına gönderildi
  - 67 - [SÖZ] - KMB imzasından geldi
  - 68 - [SÖZ] - Arşivlendi
  - 70 - [YM] - YM onayı bekleniyor
  - 71 - [YM] - Hatalı/Eksik Bilgi
  - 72 - [YM] - YM tarafından onaylandı
  - 80 - [PYS] - Protokol onaylandı
  - 81 - [YM] - Baseline alındı
- `Tavan Bütçe Belirleme Şekli` (Choice, Dropdown):
  - Kapsam Belirleme
  - Planlama Sonrası
  - İş Analizi Sonrası

---

<a id="liste-21"></a>
## 21. Riskler

- **Entity type:** RiskListesiList
- **GUID:** 5c18ca10-f9f0-4a5f-b9ec-cfb6cd18d1fa
- **URL:** http://pys.softtech/kby/Lists/RiskListesi
- **Kayıt sayısı:** 1249
- **Alan sayısı:** 107

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Risk_x0020_Kayna_x011f__x0131_` | Risk Kaynağı | Risk Kaynağı | Choice | Evet | mode=Dropdown Seçenekler: 1- Projede bağımlılıkların izlenmemesi; 2- Proje ilerleyişinin etkin bir şekilde izlenmemesi veya raporlanmaması; 3- Projelerde değişiklik yönetiminin etkin yapılamaması; 4- Projelerde mimari görüşün zamanında alınmaması; 5- Proje eforlarının doğru şekilde belirlenememesi; 6- Yeni teknolojilerin kullanılması; 7- Dış Firma bağımlılıkları; 8- Kamu kuruluşu bağımlılıkları; 9- Tasarım analiz kaynaklı eksiklikler; 10- Bağımlı projelerdeki gecikmeler; 11- Bağımlı projelerdeki öncelik değişikliği; 12- BT sürüm takvimi değişikliği/Kısıtı; 13- Geliştirme kaynaklı eksiklikler; 14- Kaynak kapasitesinin azalması; 15- Müşteri gereksinimlerinin net olmaması; 16- Müşteri gereksinimlerinin geç iletilmesi; 17- Müşteri KKT/pilot sürecinin uzaması; 18- Ortam ve kurulum kaynaklı eksiklikler; 19- Planlama/etki analizi kaynaklı eksiklikler; 20- Test ekibi kaynaklı sorunlar; 21- Test senaryosu eksikliği; 22- Üst yönetim önceliklerinin değişmesi; 23- Yasal/teknik önceliklerin değişmesi; 24- Teslimatın iptal edilmesi; 25- Teslimatın zamanında tamamlanmaması; 26- Projesinin zamanında tamamlanmaması |
| 2 | `Risk_x0020_Y_x00f6_netim_x0020_S` | Risk Yönetim S | Takip Seviyesi | Choice | Evet | mode=Dropdown Seçenekler: Proje Yöneticisi; Direktör; Softtech - Üst Yönetim; Banka - Üst Yönetim |
| 3 | `Title` | Title | Risk Kısa Adı | Text | Evet | max=150 |
| 4 | `Risk_x0020_Aksiyon_x0020_Sorumlu` | Risk Aksiyon Sorumlu | Risk Aksiyon Sorumlusu | Lookup | Hayır | hedef liste=Kişi Listesi, gösterilen alan=Title |
| 5 | `Aksiyon_x0020_Sahibi_x0020_Direk` | Aksiyon Sahibi Direk | Aksiyon Sahibi Direktörlük/Bölüm | Lookup | Hayır | hedef liste=bolumvedirektorlukler, gösterilen alan=Direktörlük/B_ |
| 6 | `Riskin_x0020_A_x00e7__x0131_klam` | Riskin Açıklam | Açıklama | Note | Evet |  |
| 7 | `Proje_x0020_Kodu` | Proje Kodu | Proje Kodu | Lookup | Evet | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 8 | `Teslimat_x0020_No` | Teslimat No | Teslimat No | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=LinkTitleNoMenu |
| 9 | `Durumu` | Durumu | Durumu | Choice | Evet | mode=RadioButtons Seçenekler: Açık Risk; Kapalı Risk; Sorun (Issue); Kapalı Sorun (Issue) |
| 10 | `Soruna_x0020_D_x00f6_n_x00fc__x0` | Soruna Dönü_x0 | Soruna Dönüştüğü Tarih | DateTime | Hayır | format=DateOnly |
| 11 | `Tip` | Tip | Tip | Choice | Evet | mode=RadioButtons Seçenekler: Kapsam; Takvim; Kaynak; Maliyet; Kalite |
| 12 | `Tip_2` | Tip_2 | Tip_2 | Choice | Evet | mode=Dropdown Seçenekler: Gereksinim; Tasarım; Kodlama ve Birim Test; Test ve Entegrasyon; Teknik Çözüm; Performans; Geliştirme Ortamı; Geliştirme Sistemi (Donanım Kısıtları); Şirket Yönetimi; Politikalar; İş Ortamı ve Olanaklar; Ürün; İş Gücü; Sözleşme; Müşteri; Alt Yüklenici ve Tedarikçi |
| 13 | `Etki_x0020_A_x00e7__x0131_klamas` | Etki Açıklamas | Etki Açıklaması | Note | Evet |  |
| 14 | `Etkiledi_x011f_i_x0020_Teslimat_` | Etkilediği Teslimat_ | Etkilediği Teslimat(lar) | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=LinkTitleNoMenu |
| 15 | `Etkiledi_x011f_i_x0020_Proje_x00` | Etkilediği Proje_x00 | Etkilediği Proje(ler) | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 16 | `Olas_x0131_l_x0131_k` | Olasılık | Olasılık | Choice | Evet | mode=Dropdown Seçenekler: 1; 2; 3; 4 |
| 17 | `Etki` | Etki | Etki | Choice | Evet | mode=Dropdown Seçenekler: 1; 2; 3; 4 |
| 18 | `Puan` | Puan | Puan | Calculated | Hayır | formula==Etki+Olasılık (sonuç: Number) |
| 19 | `Renk` | Renk | Renk | Calculated | Hayır | formula==IF(Puan<5,"Yeşil",IF(Puan=5,"Sarı",IF(Puan>5,"Kırmızı"))) (sonuç: Text) |
| 20 | `Status_x0020_Indicator` | Status Indicator | Status Indicator | Calculated | Hayır | formula==IF(Puan<5,"#92d050",IF(Puan=5,"#ffde00",IF(Puan>5,"#ff3232"))) (sonuç: Text) |
| 21 | `Bir_x0020__x00d6_nceki_x0020_Pua` | Bir Önceki Pua | Bir Önceki Puan | Calculated | Hayır | formula==Bir Önceki Etk+Bir Önceki Ola (sonuç: Text) |
| 22 | `Aksiyon_x0020_Plan_x0131_` | Aksiyon Planı | Aksiyon Planı | Choice | Evet | mode=Dropdown Seçenekler: Kaçınma; Devir; Azaltma; Kabul Etme |
| 23 | `Aksiyon_x0020_A_x00e7__x0131_kla` | Aksiyon Açıkla | Aksiyon Açıklama | Note | Evet |  |
| 24 | `Azalt_x0131_c_x0131__x0020_Faali` | Azaltıcı Faali | Azaltıcı Faaliyetler/Sonuçlar | Note | Hayır |  |
| 25 | `Aksiyon_x0020_Hedef_x0020_Tarihi` | Aksiyon Hedef Tarihi | Aksiyon Hedef Tarihi | DateTime | Evet | format=DateOnly |
| 26 | `Etkile_x015f_imli_x0020_Riskler` | Etkileşimli Riskler | Etkileşimli Riskler | LookupMulti | Hayır | hedef liste=Riskler, gösterilen alan=LinkTitleNoMenu |
| 27 | `Proje_x002f_Teslimat_x0020_Sahib` | Proje/Teslimat Sahib | Proje/Teslimat Sahibi Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Title |
| 28 | `Ana_x0020_Sorumlu_x0020_Direkt_x` | Ana Sorumlu Direkt_x | Risk Aksiyon Sahibi Direktörlük/Bölüm_eski | Lookup | Evet | hedef liste=Direktörlükler/Birimler, gösterilen alan=LinkTitleNoMenu |
| 29 | `Sorumlu0` | Sorumlu0 | Risk Aksiyon Sorumlusu_eski | Text | Evet | max=255 |
| 30 | `Risk_x0020_Takip_x0020_Sorumlusu` | Risk Takip Sorumlusu | Risk Takip Sorumlusu_eski | Text | Hayır | max=255 |
| 31 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 32 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 33 | `LinkTitleNoMenu` | LinkTitleNoMenu | Risk Kısa Adı | Computed | Hayır |  |
| 34 | `LinkTitle` | LinkTitle | Risk Kısa Adı | Computed | Hayır |  |
| 35 | `LinkTitle2` | LinkTitle2 | Risk Kısa Adı | Computed | Hayır | Gizli |
| 36 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 37 | `Proje_x0020_Kodu_x003a_Proje_x00` | Proje Kodu:Proje_x00 | Proje Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 38 | `Teslimat_x0020_No_x003a_Teslimat` | Teslimat No:Teslimat | Teslimat Adı | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=Teslimat Adı |
| 39 | `Risk_x0020_Aksiyon_x0020_Sahibi_` | Risk Aksiyon Sahibi_ | Risk Aksiyon Sahibi Direktörlük:E-Posta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=E-posta |
| 40 | `WFRiskle` | WFRiskle | WF_Riskler | WorkflowStatus | Hayır |  |
| 41 | `Aksiyon_x0020_Sahibi_x0020_Direk0` | Aksiyon Sahibi Direk0 | Aksiyon Sahibi Direktörlük/Bölüm:Eposta | Lookup | Hayır | hedef liste=bolumvedirektorlukler, gösterilen alan=Eposta |
| 42 | `test` | test | test | WorkflowStatus | Hayır |  |
| 43 | `Author` | Author | Created By | User | Hayır |  |
| 44 | `Risk_x0020_Kapanma_x0020_Tarihi` | Risk Kapanma Tarihi | Risk Kapanma Tarihi | DateTime | Hayır | format=DateOnly |
| 45 | `OncekiDurumu` | OncekiDurumu | OncekiDurumu | Choice | Hayır | mode=Dropdown Seçenekler: Açık Risk; Kapalı Risk; Sorun (Issue); Kapalı Sorun (Issue) |
| 46 | `Aksiyon_x0020_Sahibi_x0020_Direk1` | Aksiyon Sahibi Direk1 | Aksiyon Sahibi Direktörlük/Bölüm:IDNo | Lookup | Hayır | hedef liste=bolumvedirektorlukler, gösterilen alan=IDNo |
| 47 | `Proje_x0020_Kodu_x003a_Proje_x000` | Proje Kodu:Proje_x000 | Risk Takip Sorumlusu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 48 | `Proje_x0020_Kodu_x003a_Ana_x0020` | Proje Kodu:Ana_x0020 | Proje Kodu:Ana Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Sorumlu Direkt_x5 |
| 49 | `Teslimat_x0020_No_x003a__x0130_l` | Teslimat No:İl | Teslimat No:İlişkili Talep (WT) | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=İlişkili Talep0 |
| 50 | `A_x00e7__x0131_k_x0020_Risk` | Açık Risk | Açık Risk | Calculated | Hayır | formula==IF(OR(Durumu="Açık Risk",Durumu="Sorun (Issue)"),ID&" - "&Title,"") (sonuç: Text) |
| 51 | `Teslimat_x0020_No_x003a_A_x015f_` | Teslimat No:Aş | Teslimat No:Aşaması (C) | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=Aşaması _x0028 |
| 52 | `Proje_x0020_Kodu_x003a_Durum_x00` | Proje Kodu:Durum_x00 | Proje Kodu:Durum (CT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 53 | `Proje_x002f_Teslimat_x0020_Sahib0` | Proje/Teslimat Sahib0 | Proje/Teslimat Sahibi Direktörlük:Yetkinlik Hattı Lideri (WT) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Portföy Yöneti |
| 54 | `Proje_x0020_Kodu_x003a_YHL_x0028` | Proje Kodu:YHL_x0028 | Proje Kodu:YHL(WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=YHL(WT) |
| 55 | `Proje_x0020_Kodu_x003a_Biti_x015` | Proje Kodu:Biti_x015 | Proje Kodu:Bitiş (Plan/Gerçek) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=MP Baseline Biti_x01 |
| 56 | `Proje_x0020_Kodu_x003a_Biti_x0150` | Proje Kodu:Biti_x0150 | Proje Kodu:Bitiş (Protokol) (WD) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Bitiş Tarihi _ |
| 57 | `ID` | ID | ID | Counter | Hayır |  |
| 58 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 59 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 60 | `Created` | Created | Created | DateTime | Hayır |  |
| 61 | `Editor` | Editor | Modified By | User | Hayır |  |
| 62 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 63 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 64 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 65 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 66 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 67 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 68 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 69 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 70 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 71 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 72 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 73 | `Order` | Order | Order | Number | Hayır | Gizli |
| 74 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 75 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 76 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 77 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 78 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 79 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 80 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 81 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 82 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 83 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 84 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 85 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 86 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 87 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 88 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 89 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 90 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 91 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 92 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 93 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 94 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 95 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 96 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 97 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 98 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 99 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 100 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 101 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 102 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 103 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 104 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 105 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 106 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 107 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Risk Kaynağı` (Choice, Dropdown):
  - 1- Projede bağımlılıkların izlenmemesi
  - 2- Proje ilerleyişinin etkin bir şekilde izlenmemesi veya raporlanmaması
  - 3- Projelerde değişiklik yönetiminin etkin yapılamaması
  - 4- Projelerde mimari görüşün zamanında alınmaması
  - 5- Proje eforlarının doğru şekilde belirlenememesi
  - 6- Yeni teknolojilerin kullanılması
  - 7- Dış Firma bağımlılıkları
  - 8- Kamu kuruluşu bağımlılıkları
  - 9- Tasarım analiz kaynaklı eksiklikler
  - 10- Bağımlı projelerdeki gecikmeler
  - 11- Bağımlı projelerdeki öncelik değişikliği
  - 12- BT sürüm takvimi değişikliği/Kısıtı
  - 13- Geliştirme kaynaklı eksiklikler
  - 14- Kaynak kapasitesinin azalması
  - 15- Müşteri gereksinimlerinin net olmaması
  - 16- Müşteri gereksinimlerinin geç iletilmesi
  - 17- Müşteri KKT/pilot sürecinin uzaması
  - 18- Ortam ve kurulum kaynaklı eksiklikler
  - 19- Planlama/etki analizi kaynaklı eksiklikler
  - 20- Test ekibi kaynaklı sorunlar
  - 21- Test senaryosu eksikliği
  - 22- Üst yönetim önceliklerinin değişmesi
  - 23- Yasal/teknik önceliklerin değişmesi
  - 24- Teslimatın iptal edilmesi
  - 25- Teslimatın zamanında tamamlanmaması
  - 26- Projesinin zamanında tamamlanmaması
- `Takip Seviyesi` (Choice, Dropdown):
  - Proje Yöneticisi
  - Direktör
  - Softtech - Üst Yönetim
  - Banka - Üst Yönetim
- `Durumu` (Choice, RadioButtons):
  - Açık Risk
  - Kapalı Risk
  - Sorun (Issue)
  - Kapalı Sorun (Issue)
- `Tip` (Choice, RadioButtons):
  - Kapsam
  - Takvim
  - Kaynak
  - Maliyet
  - Kalite
- `Tip_2` (Choice, Dropdown):
  - Gereksinim
  - Tasarım
  - Kodlama ve Birim Test
  - Test ve Entegrasyon
  - Teknik Çözüm
  - Performans
  - Geliştirme Ortamı
  - Geliştirme Sistemi (Donanım Kısıtları)
  - Şirket Yönetimi
  - Politikalar
  - İş Ortamı ve Olanaklar
  - Ürün
  - İş Gücü
  - Sözleşme
  - Müşteri
  - Alt Yüklenici ve Tedarikçi
- `Olasılık` (Choice, Dropdown):
  - 1
  - 2
  - 3
  - 4
- `Etki` (Choice, Dropdown):
  - 1
  - 2
  - 3
  - 4
- `Aksiyon Planı` (Choice, Dropdown):
  - Kaçınma
  - Devir
  - Azaltma
  - Kabul Etme
- `OncekiDurumu` (Choice, Dropdown):
  - Açık Risk
  - Kapalı Risk
  - Sorun (Issue)
  - Kapalı Sorun (Issue)

---

<a id="liste-22"></a>
## 22. Sunum-Şablon

- **Entity type:** SunumlarList
- **GUID:** f26ed165-f1cc-4f5a-925b-9b69d8064e9b
- **URL:** http://pys.softtech/kby/Lists/sunumlar
- **Kayıt sayısı:** 3518
- **Alan sayısı:** 66

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Yap_x0131_lacak_x0020__x0130__x0` | Yapılacak İ_x0 | Yapılacak İşi Seçiniz | Choice | Evet | mode=Dropdown Seçenekler: KMK Sunumu; Teslimat Kapanış Şablonu; Teslimat Öteleme Şablonu |
| 2 | `_x0130__x015f_lem_x0020_Durumu` | İşlem Durumu | İşlem Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Bekliyor; Tamamlandı |
| 3 | `Proje_x0020_Kodu` | Proje Kodu | Proje Kodu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Kodu&Adı |
| 4 | `Teslimat` | Teslimat | Teslimat | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=Açık Teslimatl |
| 5 | `Title` | Title | Not | Text | Hayır | max=255 |
| 6 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 7 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 8 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 9 | `LinkTitleNoMenu` | LinkTitleNoMenu | Not | Computed | Hayır |  |
| 10 | `LinkTitle` | LinkTitle | Not | Computed | Hayır |  |
| 11 | `LinkTitle2` | LinkTitle2 | Not | Computed | Hayır | Gizli |
| 12 | `Proje_x0020_Kodu_x003a_Proje_x00` | Proje Kodu:Proje_x00 | Proje Kodu:Proje Kodu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Title |
| 13 | `Author` | Author | Created By | User | Hayır |  |
| 14 | `Teslimat_x003a_Teslimat` | Teslimat:Teslimat | Teslimat:Teslimat | LookupMulti | Hayır | hedef liste=Teslimatlar, gösterilen alan=Title |
| 15 | `agent_user_info` | agent_user_info | agent_user_info | Text | Hayır | max=255 |
| 16 | `ID` | ID | ID | Counter | Hayır |  |
| 17 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 18 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 19 | `Created` | Created | Created | DateTime | Hayır |  |
| 20 | `Editor` | Editor | Modified By | User | Hayır |  |
| 21 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 22 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 23 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 24 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 25 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 26 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 27 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 28 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 29 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 30 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 31 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 32 | `Order` | Order | Order | Number | Hayır | Gizli |
| 33 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 34 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 35 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 36 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 37 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 38 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 39 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 40 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 41 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 42 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 43 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 44 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 45 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 46 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 47 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 48 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 49 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 50 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 51 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 52 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 53 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 54 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 55 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 56 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 57 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 58 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 59 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 60 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 61 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 62 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 63 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 64 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 65 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 66 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Yapılacak İşi Seçiniz` (Choice, Dropdown):
  - KMK Sunumu
  - Teslimat Kapanış Şablonu
  - Teslimat Öteleme Şablonu
- `İşlem Durumu` (Choice, Dropdown):
  - Bekliyor
  - Tamamlandı

---

<a id="liste-23"></a>
## 23. Takım Listesi

- **Entity type:** Takm_x0020_ListesiList
- **GUID:** eb0608a9-3e72-404c-aedb-47164e238cac
- **URL:** http://pys.softtech/kby/Lists/Takm Listesi
- **Kayıt sayısı:** 216
- **Alan sayısı:** 95

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Tool_x0020_Kullan_x0131_m_x0020_0` | Tool Kullanım 0 | Tool Kullanım Yetkisi Alacak Kişiler | UserMulti | Hayır |  |
| 2 | `Title` | Title | DirektorlukAdlari | Text | Hayır | max=255 |
| 3 | `Departman` | Departman | TakimListesiAdi | Text | Evet | max=255 |
| 4 | `Y_x00f6_netsel_x0020_Ki_x015f_i_` | Yönetsel Kişi_ | Yönetsel Kişi Sayısı | Number | Hayır |  |
| 5 | `Y_x00f6_netsel_x0020_Hari_x00e7_` | Yönetsel Hariç | Yönetsel Hariç Kişi Sayısı | Number | Hayır |  |
| 6 | `Y_x00f6_netsel_x0020_Ki_x015f_i_0` | Yönetsel Kişi_0 | Yönetsel Kişi Açıklaması | Note | Hayır |  |
| 7 | `_x00c7_evik_x0020_Alan` | Çevik Alan | CevikAlan | Text | Hayır | max=255 |
| 8 | `_x00c7_evik_x0020_Alan_x0020_Tak` | Çevik Alan Tak | TakimAdi | Text | Hayır | max=255 |
| 9 | `Stat_x00fc_` | Statü | Statü | Choice | Hayır | mode=Dropdown Seçenekler: Aktif; Pasif |
| 10 | `Departman_x0020_Id` | Departman Id | DirektorlukKodlari | Text | Hayır | max=255 |
| 11 | `B_x00f6_l_x00fc_m_x0020_Id` | Bölüm Id | TakimListesiKod | Text | Evet | max=255 |
| 12 | `_x00c7_evik_x0020_Alan_x0020_Id` | Çevik Alan Id | CevikAlanKodu | Text | Hayır | max=255 |
| 13 | `_x00c7_evik_x0020_Alan_x0020_Tak0` | Çevik Alan Tak0 | TakimKodu | Text | Hayır | max=255 |
| 14 | `Last_x0020_Modified_x0020_Date_x` | Last Modified Date_x | Last Modified Date (IK) | DateTime | Hayır | format=DateOnly |
| 15 | `CevikTakimKodu` | CevikTakimKodu | CevikTakimKodu | Text | Hayır | max=255 |
| 16 | `CevikTakim` | CevikTakim | CevikTakim | Text | Hayır | max=255 |
| 17 | `DirektorlukListesiKod` | DirektorlukListesiKod | DirektorlukListesiKod | Text | Hayır | max=255 |
| 18 | `DirektorlukListesiAdi` | DirektorlukListesiAdi | DirektorlukListesiAdi | Text | Hayır | max=255 |
| 19 | `MP` | MP | MP | Boolean | Hayır |  |
| 20 | `Eforlama` | Eforlama | Eforlama | Boolean | Hayır |  |
| 21 | `Not` | Not | Not | Note | Hayır |  |
| 22 | `Proje_x0020_T_x00fc_r_x00fc_` | Proje Türü | Proje Türü | Choice | Hayır | mode=Dropdown Seçenekler: MP; Dış Proje; MP ve Dış Proje; Üretim Dışı |
| 23 | `Yayg_x0131_nla_x015f_t_x0131_rma` | Yaygınlaştırma | YaygınlaştırmaHedef | Choice | Hayır | mode=Dropdown Seçenekler: Pilot; 24 Ağustos Haftası; 3 Eylül Haftası |
| 24 | `Yayg_x0131_nla_x015f_ma_x0020_Du` | Yaygınlaşma Du | Yaygınlaşma Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Başlamadı; Devam Ediyor; Tamamlandı |
| 25 | `M_x00fc_d_x00fc_rl_x00fc_k_x0020` | Müdürlük_x0020 | Müdürlük Oluştu mu? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır; Gerek Yok |
| 26 | `Efor_x0020_Matrisleri` | Efor Matrisleri | Efor Matrisleri | Choice | Hayır | mode=Dropdown Seçenekler: Eksik; Tamamlandı |
| 27 | `_x0032__x0020_talep_x0020_bottom` | 2 talep bottom | 2 talep bottom-up? | Choice | Hayır | mode=Dropdown Seçenekler: Eksik; Tamamlandı |
| 28 | `PYS_x0020_Ger_x00e7_ekle_x015f_e` | PYS Gerçekleşe | PYS Gerçekleşen Girildi mi? | Choice | Hayır | mode=Dropdown Seçenekler: Tamamlandı; Eksik |
| 29 | `Yeni_x0020_Component_x0027_lere_` | Yeni Component'lere_ | Yeni Component'lere Uyumlanıldı mı? | Choice | Hayır | mode=Dropdown Seçenekler: Tamamlandı; Eksik; Güncelleme İhtiyacı Yok |
| 30 | `Takip_x0020_Sorumlusu` | Takip Sorumlusu | Takip Sorumlusu | Choice | Hayır | mode=Dropdown Seçenekler: Murat; Gülhan; Emel |
| 31 | `PYS_x0020_Direkt_x00f6_rl_x00fc_` | PYS Direktörlü | PYS Direktörlük | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Title |
| 32 | `Yaz_x0131_l_x0131_m_x0020__x002d` | Yazılım _x002d | Yazılım - Efor Matrisi Gözden Geçirildi mi? | Choice | Hayır | mode=Dropdown Seçenekler: Kontrol Ediliyor; Tamamlandı |
| 33 | `Analiz_x0020__x002d__x0020_Efor_` | Analiz - Efor_ | Analiz - Efor Matrisi Gözden Geçirildi mi? | Choice | Hayır | mode=Dropdown Seçenekler: Kontrol Ediliyor; Tamamlandı |
| 34 | `Mimari_x0020__x002d__x0020_Efor_` | Mimari - Efor_ | Mimari - Efor Matrisi Gözden Geçirildi mi? | Choice | Hayır | mode=Dropdown Seçenekler: Kontrol Ediliyor; Tamamlandı |
| 35 | `Deneyim_x0020__x002d__x0020_Efor` | Deneyim - Efor | Deneyim - Efor Matrisi Gözden Geçirildi mi? | Choice | Hayır | mode=Dropdown Seçenekler: Kontrol Ediliyor; Tamamlandı |
| 36 | `Y_x00f6_netsel_x0020_Efor_x0020_` | Yönetsel Efor  | Yönetsel Efor Gözden Geçirilip Açıklama Girildi mi? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 37 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 38 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 39 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 40 | `LinkTitleNoMenu` | LinkTitleNoMenu | DirektorlukAdlari | Computed | Hayır |  |
| 41 | `LinkTitle` | LinkTitle | DirektorlukAdlari | Computed | Hayır |  |
| 42 | `LinkTitle2` | LinkTitle2 | DirektorlukAdlari | Computed | Hayır | Gizli |
| 43 | `PYS_x0020_Direkt_x00f6_rl_x00fc_0` | PYS Direktörlü0 | PYS Direktörlük:Direktörlük/Birim (linked to item) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=LinkTitleNoMenu |
| 44 | `ID` | ID | ID | Counter | Hayır |  |
| 45 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 46 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 47 | `Created` | Created | Created | DateTime | Hayır |  |
| 48 | `Author` | Author | Created By | User | Hayır |  |
| 49 | `Editor` | Editor | Modified By | User | Hayır |  |
| 50 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 51 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 52 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 53 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 54 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 55 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 56 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 57 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 58 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 59 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 60 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 61 | `Order` | Order | Order | Number | Hayır | Gizli |
| 62 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 63 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 64 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 65 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 66 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 67 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 68 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 69 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 70 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 71 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 72 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 73 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 74 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 75 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 76 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 77 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 78 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 79 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 80 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 81 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 82 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 83 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 84 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 85 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 86 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 87 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 88 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 89 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 90 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 91 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 92 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 93 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 94 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 95 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Statü` (Choice, Dropdown):
  - Aktif
  - Pasif
- `Proje Türü` (Choice, Dropdown):
  - MP
  - Dış Proje
  - MP ve Dış Proje
  - Üretim Dışı
- `YaygınlaştırmaHedef` (Choice, Dropdown):
  - Pilot
  - 24 Ağustos Haftası
  - 3 Eylül Haftası
- `Yaygınlaşma Durumu` (Choice, Dropdown):
  - Başlamadı
  - Devam Ediyor
  - Tamamlandı
- `Müdürlük Oluştu mu?` (Choice, Dropdown):
  - Evet
  - Hayır
  - Gerek Yok
- `Efor Matrisleri` (Choice, Dropdown):
  - Eksik
  - Tamamlandı
- `2 talep bottom-up?` (Choice, Dropdown):
  - Eksik
  - Tamamlandı
- `PYS Gerçekleşen Girildi mi?` (Choice, Dropdown):
  - Tamamlandı
  - Eksik
- `Yeni Component'lere Uyumlanıldı mı?` (Choice, Dropdown):
  - Tamamlandı
  - Eksik
  - Güncelleme İhtiyacı Yok
- `Takip Sorumlusu` (Choice, Dropdown):
  - Murat
  - Gülhan
  - Emel
- `Yazılım - Efor Matrisi Gözden Geçirildi mi?` (Choice, Dropdown):
  - Kontrol Ediliyor
  - Tamamlandı
- `Analiz - Efor Matrisi Gözden Geçirildi mi?` (Choice, Dropdown):
  - Kontrol Ediliyor
  - Tamamlandı
- `Mimari - Efor Matrisi Gözden Geçirildi mi?` (Choice, Dropdown):
  - Kontrol Ediliyor
  - Tamamlandı
- `Deneyim - Efor Matrisi Gözden Geçirildi mi?` (Choice, Dropdown):
  - Kontrol Ediliyor
  - Tamamlandı
- `Yönetsel Efor Gözden Geçirilip Açıklama Girildi mi?` (Choice, Dropdown):
  - Evet
  - Hayır

---

<a id="liste-24"></a>
## 24. Talep Planlanan Efor

- **Entity type:** ProjePlanlananEfor2018List
- **GUID:** 4681a364-3380-4cbc-816a-e2295e0b8f85
- **URL:** http://pys.softtech/kby/Lists/ProjePlanlananEfor2018
- **Kayıt sayısı:** 20220
- **Alan sayısı:** 269

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Title` | Title | Kayıt | Text | Hayır | max=100 |
| 2 | `Durumu` | Durumu | Durumu | Choice | Evet | mode=RadioButtons Seçenekler: Güncel; Sabit |
| 3 | `M_x00fc_d_x00fc_rl_x00fc_k2019` | Müdürlük2019 | Müdürlük | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Title |
| 4 | `KMB_x0020_Talebi0` | KMB Talebi0 | KMB Talebi | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Aktif Talep |
| 5 | `Ba_x011f_lantili_x0020_Talep` | Bağlantili Talep | Bağlantılı Talep | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Kodu &_x |
| 6 | `A_x015f_ama_x0020_Ad_x0131__x002` | Aşama Adı_x002 | Aşama Adı | Choice | Evet | mode=Dropdown Seçenekler: Proje Yönetimi; Analiz; Teknik; Test; Product Owner; Geliştirme Takımı (Analist-Geliştirici); Geliştirme Takımı (Test); Destek Eforu; Kapsam/Hız Belirleme; Kalite/Konfigürasyon; Diğer |
| 7 | `D_x0131__x015f__x0020_Kaynak_x00` | Dış Kaynak_x00 | Dış Kaynak Efor Açıklama | Note | Hayır |  |
| 8 | `_x0130__x015f_in_x0020_Karma_x01` | İşin Karma_x01 | Kestirim Olgunluğu | Choice | Evet | mode=Dropdown Seçenekler: Belirsiz; Kısmen Belirgin; Net |
| 9 | `Kestirim_x0020_Metodu` | Kestirim Metodu | Kestirim Metodu | Choice | Evet | mode=Dropdown Seçenekler: Delphi Yöntemi; Standart Bileşen Yöntemi; Benzerlik Yöntemi; İkili Mukayese Yöntemi; Diğer |
| 10 | `Kestirim_x0020_A_x00e7__x0131_kl` | Kestirim Açıkl | Kestirim Açıklama | Text | Hayır | max=255 |
| 11 | `Efor_x0020_Taahh_x00fc_t_x0020_D` | Efor Taahhüt D | Efor Taahhüt Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 12 | `Taahh_x00fc_t_x0020_Verememe_x00` | Taahhüt Verememe_x00 | Taahhüt Verememe Nedeni | Choice | Hayır | mode=Dropdown Seçenekler: Kapasite doluluğu; Talep içeriği net değil; Paydaştan beklenti net değil; Dış firma bağımlılığı; Teknik bağımlılık; Yetkinlik eksikliği; Talepten vazgeçildi; Paydaş taahhüdü alınamadı; Diğer; PYS Otomatik Güncelleme; Geliştirme takımının taahhüt vermemesi |
| 13 | `Taahh_x00fc_t_x0020_A_x00e7__x01` | Taahhüt Aç_x01 | Taahhüt Açıklama | Note | Hayır |  |
| 14 | `Jira_x0020_Talep_x0020_Kodu` | Jira Talep Kodu | Jira Talep Kodu | Text | Hayır | max=255 |
| 15 | `Yetkinlik_x0020_1` | Yetkinlik 1 | Yetkinlik 1 | Choice | Hayır | mode=Dropdown Seçenekler: .Net; Agile Development; Android; Angular JS; API  REST; COBOL; Data Science; DB2; DevOps (CI/CD); Diğer; IOS; Java; Javascript; Machine Learning; MCM; Microservices; MSSQL; PEGA; PL/SQL; Python; Rally; SOA  Service Oriented; Spring Boot; SQL; Test Automation (UI & Service); Vue.js; WebMethods |
| 16 | `yetk1oran` | yetk1oran | yetk1oran | Number | Hayır |  |
| 17 | `Yetkinlik_x0020_2` | Yetkinlik 2 | Yetkinlik 2 | Choice | Hayır | mode=Dropdown Seçenekler: .Net; Agile Development; Android; Angular JS; API  REST; COBOL; Data Science; DB2; DevOps (CI/CD); Diğer; IOS; Java; Javascript; Machine Learning; MCM; Microservices; MSSQL; PEGA; PL/SQL; Python; Rally; SOA  Service Oriented; Spring Boot; SQL; Test Automation (UI & Service); Vue.js; WebMethods |
| 18 | `yetk2oran` | yetk2oran | yetk2oran | Number | Hayır |  |
| 19 | `Yetkinlik_x0020_3` | Yetkinlik 3 | Yetkinlik 3 | Choice | Hayır | mode=Dropdown Seçenekler: .Net; Agile Development; Android; Angular JS; API  REST; COBOL; Data Science; DB2; DevOps (CI/CD); Diğer; IOS; Java; Javascript; Machine Learning; MCM; Microservices; MSSQL; PEGA; PL/SQL; Python; Rally; SOA  Service Oriented; Spring Boot; SQL; Test Automation (UI & Service); Vue.js; WebMethods |
| 20 | `yetk3oran` | yetk3oran | yetk3oran | Number | Hayır |  |
| 21 | `Yetkinlik_x0020_4` | Yetkinlik 4 | Yetkinlik 4 | Choice | Hayır | mode=Dropdown Seçenekler: .Net; Agile Development; Android; Angular JS; API  REST; COBOL; Data Science; DB2; DevOps (CI/CD); Diğer; IOS; Java; Javascript; Machine Learning; MCM; Microservices; MSSQL; PEGA; PL/SQL; Python; Rally; SOA  Service Oriented; Spring Boot; SQL; Test Automation (UI & Service); Vue.js; WebMethods |
| 22 | `yetk4oran` | yetk4oran | yetk4oran | Number | Hayır |  |
| 23 | `SIM_x0020_2020_x0020_06` | SIM 2020 06 | SIM 2022 Q1 | Number | Hayır |  |
| 24 | `SIM_x0020_2020_x0020_07` | SIM 2020 07 | SIM 2022 Q2 | Number | Hayır |  |
| 25 | `SIM_x0020_2020_x0020_08` | SIM 2020 08 | SIM 2022 Q3 | Number | Hayır |  |
| 26 | `SIM_x0020_2020_x0020_09` | SIM 2020 09 | SIM 2022 Q4 | Number | Hayır |  |
| 27 | `SIM_x0020_2021_x0020__x015e_ubat` | SIM 2021 Şubat | SIM2023Q1 | Number | Hayır |  |
| 28 | `SIM2023Q2` | SIM2023Q2 | SIM2023Q2 | Number | Hayır |  |
| 29 | `SIM2023Q3` | SIM2023Q3 | SIM2023Q3 | Number | Hayır |  |
| 30 | `SIM2023Q4` | SIM2023Q4 | SIM2023Q4 | Number | Hayır |  |
| 31 | `SIM_x0020_2024_x0020_Ocak` | SIM 2024 Ocak | SIM 2024 Ocak | Calculated | Hayır | formula==SIM2023Q4/3 (sonuç: Number) |
| 32 | `SIM_x0020_2024_x0020__x015e_ubat` | SIM 2024 Şubat | SIM 2024 Şubat-Mart | Number | Hayır |  |
| 33 | `SIM_x0020_2024_x0020_Q2` | SIM 2024 Q2 | SIM 2024 Q2 | Number | Hayır |  |
| 34 | `SIM_x0020_2024_x0020_Q3` | SIM 2024 Q3 | SIM 2024 Q3 | Number | Hayır |  |
| 35 | `SIM_x0020_2024_x0020_Q4` | SIM 2024 Q4 | SIM 2024 Q4 | Number | Hayır |  |
| 36 | `SIM_x0020_2025_x0020_Ocak_x0020_` | SIM 2025 Ocak  | SIM 2025 Ocak ve Sonrası | Number | Hayır |  |
| 37 | `G_x0020_2020_x0020_06` | G 2020 06 | G 2022 Q1 | Number | Hayır |  |
| 38 | `G_x0020_2020_x0020_07` | G 2020 07 | G 2022 Q2 | Number | Hayır |  |
| 39 | `G_x0020_2020_x0020_08` | G 2020 08 | G 2022 Q3 | Number | Hayır |  |
| 40 | `G_x0020_2020_x0020_09` | G 2020 09 | G 2022 Q4 | Number | Hayır |  |
| 41 | `G_x00fc_ncel_x0020_Efor_x0020__x` | Güncel Efor _x | G2023Q1 | Number | Hayır |  |
| 42 | `G2023Q2` | G2023Q2 | G2023Q2 | Number | Hayır |  |
| 43 | `G2023Q3` | G2023Q3 | G2023Q3 | Number | Hayır |  |
| 44 | `G2023Q4` | G2023Q4 | G2023Q4 | Number | Hayır |  |
| 45 | `G_x0020_2024_x0020_Ocak` | G 2024 Ocak | G 2024 Ocak | Calculated | Hayır | formula==G2023Q4/3 (sonuç: Number) |
| 46 | `G_x0020_2024_x0020__x015e_ubat_x` | G 2024 Şubat_x | G 2024 Şubat-Mart | Number | Hayır |  |
| 47 | `G_x0020_2024_x0020_Q2` | G 2024 Q2 | G 2024 Q2 | Number | Hayır |  |
| 48 | `G_x0020_2024_x0020_Q3` | G 2024 Q3 | G 2024 Q3 | Number | Hayır |  |
| 49 | `G_x0020_2024_x0020_Q4` | G 2024 Q4 | G 2024 Q4 | Number | Hayır |  |
| 50 | `_x0130_lk_x0020_Protokol` | İlk Protokol | İlk Protokol | Number | Hayır |  |
| 51 | `Not` | Not | Not | Note | Hayır |  |
| 52 | `SIM_x0020_2020_x0020_03` | SIM 2020 03 | SIM 2021 Q2 | Number | Hayır |  |
| 53 | `SIM_x0020_2020_x0020_04` | SIM 2020 04 | SIM 2021 Q3 | Number | Hayır |  |
| 54 | `SIM_x0020_2020_x0020_05` | SIM 2020 05 | SIM 2021 Q4 | Number | Hayır |  |
| 55 | `GNC_x0020_2018_x0020__x00d6_nces` | GNC 2018 Önces | G 2020 Öncesi | Number | Hayır |  |
| 56 | `G2018H1` | G2018H1 | G 2020 H1 | Number | Hayır |  |
| 57 | `GNC_x0020_2019_x0020_Q3` | GNC 2019 Q3 | G 08 | Number | Hayır |  |
| 58 | `G_x0020_2019_x0020_09` | G 2019 09 | G 09 | Number | Hayır |  |
| 59 | `G_x0020_2019_x0020_10` | G 2019 10 | G 10 | Number | Hayır |  |
| 60 | `G_x0020_2019_x0020_11` | G 2019 11 | G 11 | Number | Hayır |  |
| 61 | `G_x0020_2019_x0020_12` | G 2019 12 | G 12 | Number | Hayır |  |
| 62 | `G_x0020_2020_x0020_01` | G 2020 01 | G 2021 01 | Number | Hayır |  |
| 63 | `G_x0020_2020_x0020_Sonras_x0131_` | G 2020 Sonrası | G 2021 Q1 | Number | Hayır |  |
| 64 | `G_x00fc_ncel` | Güncel | Güncel (CN) | Calculated | Hayır | formula==((1+13%)*(G Q1+G Q2+G Q3+G Q4+G2021Oncesi+G 2020 Sonrası+G 2020 03+G 2020 04+G 2020 05+G 2020 06+G 2020 07+G 2020 08+G 2020 09+Güncel Efor _x+G2023Q2+G2023Q3+G2023Q4+G 2024 Q2+G 2024 Q3+G 2024 Q4+G 2024 Şubat_x)) (sonuç: Number) |
| 65 | `_x0030_1_x0020_P_x002d_G` | 01 P-G | SIM 2020 Öncesi | Number | Hayır |  |
| 66 | `SIM2018H1` | SIM2018H1 | SIM 2020 H1 | Number | Hayır |  |
| 67 | `SIM_x0020_2019_x0020_Q3_x003e_` | SIM 2019 Q3> | SIM 08 | Number | Hayır |  |
| 68 | `SIM_x0020_2019_x0020_09` | SIM 2019 09 | SIM 09 | Number | Hayır |  |
| 69 | `SIM_x0020_2019_x0020_10` | SIM 2019 10 | SIM 10 | Number | Hayır |  |
| 70 | `SIM_x0020_2019_x0020_11` | SIM 2019 11 | SIM 11 | Number | Hayır |  |
| 71 | `SIM_x0020_2019_x0020_12` | SIM 2019 12 | SIM 12 | Number | Hayır |  |
| 72 | `SIM_x0020_2020_x0020_01` | SIM 2020 01 | SIM 2021 01 | Number | Hayır |  |
| 73 | `SIM_x0020_2020_x0020_Sonras_x013` | SIM 2020 Sonras_x013 | SIM 2021 Q1 | Number | Hayır |  |
| 74 | `Toplam_x0020_Efor_x0020__x0028_G0` | Toplam Efor (G0 | SIM Toplam | Calculated | Hayır | formula==SIM2021Oncesi+SIM 2020 Sonras_x013+SIM 2020 03+SIM 2020 04+SIM 2020 05+SIM 2020 06+SIM 2020 07+SIM 2020 08+SIM 2020 09+SIM 2021 Şubat+SIM2023Q2+SIM2023Q3+SIM2023Q4+SIM 2024 Q2+SIM 2024 Q3+SIM 2024 Q4+SIM 2024 Şubat+SIM 2025 Ocak +SIM Q1+SIM Q2+SIM Q3+SIM Q4 (sonuç: Number) |
| 75 | `B_x0020_2018_x0020__x00d6_ncesi` | B 2018 Öncesi | B 2020 Öncesi | Number | Hayır |  |
| 76 | `B2018H1` | B2018H1 | B 2020 H1 | Number | Hayır |  |
| 77 | `B_x0020_2019_x0020_Q3` | B 2019 Q3 | B 08 | Number | Hayır |  |
| 78 | `B_x0020_2019_x0020_09` | B 2019 09 | B 09 | Number | Hayır |  |
| 79 | `B_x0020_2019_x0020_10` | B 2019 10 | B 10 | Number | Hayır |  |
| 80 | `B_x0020_2019_x0020_11` | B 2019 11 | B 11 | Number | Hayır |  |
| 81 | `B_x0020_2019_x0020_12` | B 2019 12 | B 12 | Number | Hayır |  |
| 82 | `B_x0020_2020_x0020_01` | B 2020 01 | B 2021 01 | Number | Hayır |  |
| 83 | `B_x0020_2020_x0020_Sonras_x0131_` | B 2020 Sonrası | B 2021 Q1 | Number | Hayır |  |
| 84 | `Baseline` | Baseline | Baseline (CN) | Calculated | Hayır | formula==B2021Oncesi+B 2020 Sonrası+B 2020 03+B 2020 04+B 2020 05+B 2020 06+B 2020 07+B 2020 08+B 2020 09+B 2021 Şubat_x+B2023Q2+B2023Q3+B2023Q4+B 2024 Q2+B 2024 Q3+B 2024 Q4+B 2024 Şubat_x+B Q1+B Q2+B Q3+B Q4 (sonuç: Number) |
| 85 | `Baseline_x0020_Tarihi_x0020__x00` | Baseline Tarihi _x00 | Baseline Tarihi (WD) | DateTime | Hayır | format=DateOnly |
| 86 | `Fark_x0020__x0028_Baseline_x002d` | Fark (Baseline_x002d | Fark (Güncel-Baseline) | Number | Hayır |  |
| 87 | `G_x00fc_ncel0` | Güncel0 | Güncel | Number | Hayır |  |
| 88 | `Baseline0` | Baseline0 | Baseline | Number | Hayır |  |
| 89 | `SIM_x0020_2018_x0020__x00d6_nces` | SIM 2018 Önces | Master Plan | Number | Hayır |  |
| 90 | `FilterValue_x0020__x0028_CN_x002` | FilterValue (CN_x002 | FilterValue (CN) | Calculated | Hayır | formula==Baseline0+Güncel0 (sonuç: Number) |
| 91 | `Proje_x0020_Kodu_x0020__x0028_WT` | Proje Kodu (WT | Proje Kodu (WT) | Text | Hayır | max=255 |
| 92 | `Proje_x0020_Durumu_x0020__x0028_` | Proje Durumu ( | Proje Durumu (WT) | Text | Hayır | max=255 |
| 93 | `Proje_x0020_Y_x00f6_neticisi_x00` | Proje Yöneticisi_x00 | Proje Yöneticisi (WT) | Text | Hayır | max=255 |
| 94 | `Y_x00fc_r_x00fc_rl_x00fc_kteki_x` | Yürürlükteki_x | Yürürlükteki Protokol (WT) | Text | Hayır | max=255 |
| 95 | `Proje_x003a__x0020_Kodu` | Proje: Kodu | Proje Kodu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Title |
| 96 | `EGP_x0020__x0130__x00e7_in_x0020` | EGP İçin_x0020 | EGP İçin mi? | Boolean | Hayır |  |
| 97 | `B_x0020_2020_x0020_03` | B 2020 03 | B 2021 Q2 | Number | Hayır |  |
| 98 | `B_x0020_2020_x0020_04` | B 2020 04 | B 2021 Q3 | Number | Hayır |  |
| 99 | `B_x0020_2020_x0020_05` | B 2020 05 | B 2021 Q4 | Number | Hayır |  |
| 100 | `B_x0020_2020_x0020_06` | B 2020 06 | B 2022 Q1 | Number | Hayır |  |
| 101 | `B_x0020_2020_x0020_07` | B 2020 07 | B 2022 Q2 | Number | Hayır |  |
| 102 | `B_x0020_2020_x0020_08` | B 2020 08 | B 2022 Q3 | Number | Hayır |  |
| 103 | `B_x0020_2020_x0020_09` | B 2020 09 | B 2022 Q4 | Number | Hayır |  |
| 104 | `B_x0020_2021_x0020__x015e_ubat_x` | B 2021 Şubat_x | B2023Q1 | Number | Hayır |  |
| 105 | `G_x0020_2020_x0020_03` | G 2020 03 | G 2021 Q2 | Number | Hayır |  |
| 106 | `G_x0020_2020_x0020_04` | G 2020 04 | G 2021 Q3 | Number | Hayır |  |
| 107 | `G_x0020_2020_x0020_05` | G 2020 05 | G 2021 Q4 | Number | Hayır |  |
| 108 | `Talep_x002f_Portf_x00f6_y_x0020_` | Talep/Portföy  | Efor Portföy Bilgisi | Choice | Hayır | mode=Dropdown Seçenekler: None; Teknik Zorunluluk; Yasal Zorunluluk; Finansal; İş Birimi ve Çevik; İşBirimi-NYDO ve Kurumsal Ödemeler; İşBirimi-Bireysel Pazarlama Çevik; İşBirimi-Ticari Bankacılık Deneyim Çevik; İşBirimi-KOBİ ve İşletme Çevik; İşBirimi-Çevik Otomasyon; İşBirimi-Dijital Bankacılık Deneyim Çevik; Stratejik-Geleceğin Dijital Müşteri Deneyimi; Stratejik-Ödeme Sistemlerinde Dönüşüm; Stratejik-Tarımda Dönüşüm; Stratejik-Sürdürülebilirlik; Stratejik-Kurum İçi Girişimcilik; Stratejik-Yeni Nesil Çalışma Modeli ve Çalışan Deneyimi; Stratejik-Bireysel Dijital Dönüşüm; Stratejik-Yapay Zeka; Stratejik-Şube Dijital Dönüşüm; Stratejik-Merkezi Operasyon Dönüşüm; Stratejik-Ticari Dijital Dönüşüm; Stratejik-Kripton; Dış Proje |
| 109 | `Efor_x0020_Teslimat_x0020__x0130` | Efor Teslimat _x0130 | Efor Teslimat İlişkisi | Text | Hayır | max=255 |
| 110 | `BaglantiliTalepKodu_x0028_WT_x00` | BaglantiliTalepKodu(WT_x00 | BaglantiliTalepKodu(WT) | Text | Hayır | max=255 |
| 111 | `Kay_x0131_t_x0020_ID` | Kayıt ID | Kayıt ID | Calculated | Hayır | formula==ID (sonuç: Text) |
| 112 | `ID_x0020_No` | ID No | ID No | Text | Hayır | max=255 |
| 113 | `S_x0130_M_x0020_2021_x0020_Topla` | SİM 2021 Topla | SIM 2022 Toplam | Calculated | Hayır | formula==SIM 2020 06+SIM 2020 07+SIM 2020 08+SIM 2020 09 (sonuç: Number) |
| 114 | `KMBTalebiTalepKoduAdi_x0020__x00` | KMBTalebiTalepKoduAdi _x00 | KMBTalebiTalepKoduAdi (WT) | Text | Hayır | max=255 |
| 115 | `B2023Q2` | B2023Q2 | B2023Q2 | Number | Hayır |  |
| 116 | `B2023Q3` | B2023Q3 | B2023Q3 | Number | Hayır |  |
| 117 | `B2023Q4` | B2023Q4 | B2023Q4 | Number | Hayır |  |
| 118 | `B2024SubatveSonrasi` | B2024SubatveSonrasi | B2024SubatveSonrasi | Number | Hayır |  |
| 119 | `G2021Oncesi` | G2021Oncesi | G2021Oncesi | Calculated | Hayır | formula==G2018H1+GNC 2018 Önces+G 2020 01+GNC 2019 Q3+G 2019 09+G 2019 10+G 2019 11+G 2019 12 (sonuç: Number) |
| 120 | `B2021Oncesi` | B2021Oncesi | B2021Oncesi | Calculated | Hayır | formula==B2018H1+B 2018 Öncesi+B 2020 01+B 2019 Q3+B 2019 09+B 2019 10+B 2019 11+B 2019 12 (sonuç: Number) |
| 121 | `SIM2021Oncesi` | SIM2021Oncesi | SIM2021Oncesi | Calculated | Hayır | formula==SIM2018H1+01 P-G+SIM 2020 01+SIM 2019 Q3>+SIM 2019 09+SIM 2019 10+SIM 2019 11+SIM 2019 12 (sonuç: Number) |
| 122 | `SIM_x0020_2023_x0020_Toplam` | SIM 2023 Toplam | SIM 2023 Toplam | Calculated | Hayır | formula==SIM 2021 Şubat+SIM2023Q2+SIM2023Q3+SIM2023Q4 (sonuç: Text) |
| 123 | `B_x0020_2024_x0020_Q2` | B 2024 Q2 | B 2024 Q2 | Number | Hayır |  |
| 124 | `B_x0020_2024_x0020_Q3` | B 2024 Q3 | B 2024 Q3 | Number | Hayır |  |
| 125 | `B_x0020_2024_x0020_Q4` | B 2024 Q4 | B 2024 Q4 | Number | Hayır |  |
| 126 | `SIM_x0020_2024_x0020_Q1` | SIM 2024 Q1 | SIM 2024 Q1 | Calculated | Hayır | formula==SIM 2024 Ocak+SIM 2024 Şubat (sonuç: Number) |
| 127 | `G_x0020_2024_x0020_Q1` | G 2024 Q1 | G 2024 Q1 | Calculated | Hayır | formula==G 2024 Şubat_x+G 2024 Ocak (sonuç: Text) |
| 128 | `SIM2024SubatveSonrasi` | SIM2024SubatveSonrasi | SIM2024SubatveSonrasi | Number | Hayır |  |
| 129 | `G2024SubatveSonrasi` | G2024SubatveSonrasi | G2024SubatveSonrasi | Number | Hayır |  |
| 130 | `B_x0020_2024_x0020_Ocak` | B 2024 Ocak | B 2024 Ocak | Calculated | Hayır | formula==B2023Q4/3 (sonuç: Number) |
| 131 | `B_x0020_2024_x0020__x015e_ubat_x` | B 2024 Şubat_x | B 2024 Şubat-Mart | Number | Hayır |  |
| 132 | `B_x0020_2024_x0020_Q1` | B 2024 Q1 | B 2024 Q1 | Calculated | Hayır | formula==B 2024 Şubat_x+B 2024 Ocak (sonuç: Number) |
| 133 | `SIM_x0020_Toplam_x0020__x0028_TM` | SIM Toplam (TM | SIM Toplam (TMP) | Calculated | Hayır | formula==SIM2021Oncesi+SIM 2020 Sonras_x013+SIM 2020 03+SIM 2020 04+SIM 2020 05+SIM 2020 06+SIM 2020 07+SIM 2020 08+SIM 2020 09+SIM 2021 Şubat+SIM2023Q2+SIM2023Q3+SIM2023Q4+SIM2024SubatveSonrasi (sonuç: Number) |
| 134 | `G_x00fc_ncel_x0020__x0028_CN_x00` | Güncel (CN_x00 | G Toplam | Calculated | Hayır | formula==((1)*(G Q1+G Q2+G Q3+G Q4+G2021Oncesi+G 2020 Sonrası+G 2020 03+G 2020 04+G 2020 05+G 2020 06+G 2020 07+G 2020 08+G 2020 09+Güncel Efor _x+G2023Q2+G2023Q3+G2023Q4+G 2024 Q2+G 2024 Q3+G 2024 Q4+G 2024 Şubat_x)) (sonuç: Number) |
| 135 | `Baseline_x0020__x0028_CN_x0029__` | Baseline (CN)_ | Baseline (CN) (TMP) | Calculated | Hayır | formula==B2021Oncesi+B 2020 Sonrası+B 2020 03+B 2020 04+B 2020 05+B 2020 06+B 2020 07+B 2020 08+B 2020 09+B 2021 Şubat_x+B2023Q2+B2023Q3+B2023Q4+B2024SubatveSonrasi (sonuç: Number) |
| 136 | `SIM_x0020_2024_x0020_Toplam` | SIM 2024 Toplam | SIM 2024 Toplam | Calculated | Hayır | formula==SIM 2024 Q4+SIM 2024 Q3+SIM 2024 Q2+SIM 2024 Q1 (sonuç: Number) |
| 137 | `Y_x0131_l` | Yıl | Yıl | Choice | Hayır | mode=Dropdown Seçenekler: 2027; 2026; 2025; 2028 |
| 138 | `Guncel_x0020_CN_x0020_TMP` | Guncel CN TMP | Guncel CN TMP | Calculated | Hayır | formula==((1+13%)*(G2021Oncesi+G 2020 Sonrası+G 2020 03+G 2020 04+G 2020 05+G 2020 06+G 2020 07+G 2020 08+G 2020 09+Güncel Efor _x+G2023Q2+G2023Q3+G2023Q4+G 2024 Q2+G 2024 Q3+G 2024 Q4+G 2024 Şubat_x)) (sonuç: Number) |
| 139 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 140 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 141 | `LinkTitleNoMenu` | LinkTitleNoMenu | Kayıt | Computed | Hayır |  |
| 142 | `LinkTitle` | LinkTitle | Kayıt | Computed | Hayır |  |
| 143 | `LinkTitle2` | LinkTitle2 | Kayıt | Computed | Hayır | Gizli |
| 144 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 145 | `TalepPla` | TalepPla | Workflow_TPE_Kontrol | WorkflowStatus | Hayır |  |
| 146 | `Workflow` | Workflow | WF-TPE-Baseline | WorkflowStatus | Hayır |  |
| 147 | `Proje_x003a__x0020_Kodu_x003a_Du` | Proje: Kodu:Du | Proje: Durum | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 148 | `Proje_x003a__x0020_Kodu_x003a_Pr` | Proje: Kodu:Pr | Proje: Proje Yöneticisi | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 149 | `Proje_x003a__x0020_Kodu_x003a_Pr0` | Proje: Kodu:Pr0 | Proje: Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 150 | `M_x00fc_d_x00fc_rl_x00fc_k2019_x` | Müdürlük2019_x | Müdürlük:Kod | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Kod |
| 151 | `KMB_x0020_Talebi_x003a_KMB_x0020` | KMB Talebi:KMB_x0020 | Talep: KMB Öncelik Sırası | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Öncelik S_ |
| 152 | `KMB_x0020_Talebi_x003a_KMB_x00200` | KMB Talebi:KMB_x00200 | Talep: KMB Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Kodu (MP20 |
| 153 | `KMB_x0020_Talebi_x003a_KMB_x00201` | KMB Talebi:KMB_x00201 | Talep: KMB Talep Tipi | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Tipi_x0020 |
| 154 | `KMB_x0020_Talebi_x003a_Talep_x00` | KMB Talebi:Talep_x00 | Talep: Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=LinkTitleNoMenu |
| 155 | `KMB_x0020_Talebi_x003a_Talepten_` | KMB Talebi:Talepten_ | Talep: Sorumlu Direktörlük | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir3 |
| 156 | `KMB_x0020_Talebi_x0020__x0028_20` | KMB Talebi (20 | Talep: Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Talep Adı |
| 157 | `KMB_x0020_Talebi_x0020__x0028_200` | KMB Talebi (200 | Master Plan Yılı (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı0 |
| 158 | `Author` | Author | Created By | User | Hayır |  |
| 159 | `Editor` | Editor | Modified By | User | Hayır |  |
| 160 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 161 | `Created` | Created | Created | DateTime | Hayır |  |
| 162 | `M_x00fc_d_x00fc_rl_x00fc_k_x003a0` | Müdürlük_x003a0 | Firma | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Firma |
| 163 | `KMB_x0020_Talebi_x003a_Talep_x000` | KMB Talebi:Talep_x000 | KMB Talebi:Talep Kodu & Adı | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Kodu &_x |
| 164 | `KMB_x0020_Talebi_x003a_Master_x0` | KMB Talebi:Master_x0 | KMB Talebi:Master Plan Yılı (WF) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı1 |
| 165 | `KMB_x0020_Talebi_x003a_Talep_x001` | KMB Talebi:Talep_x001 | KMB Talebi:Talep Planlama Durumu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Planlama Durum0 |
| 166 | `Ba_x011f_lant_x0131_l_x0131__x000` | Bağlantılı_x000 | Bağlantılı Talep:Talep Planlama Durumu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Planlama Durum0 |
| 167 | `Ba_x011f_lant_x0131_l_x0131__x001` | Bağlantılı_x001 | Bağlantılı Talep:Master Plan Yılı (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı0 |
| 168 | `Ba_x011f_lant_x0131_l_x0131__x002` | Bağlantılı_x002 | Bağlantılı Talep:Master Plan Yılı (WF) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Master Plan Yı1 |
| 169 | `KMB_x0020_Talebi_x003a_Talep_x002` | KMB Talebi:Talep_x002 | KMB Talebi:Talep Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 170 | `KMB_x0020_Talebi_x003a_Jira_x002` | KMB Talebi:Jira_x002 | KMB Talebi:Jira Talep No | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep No |
| 171 | `KMB_x0020_Talebi_x003a_Talep_x003` | KMB Talebi:Talep_x003 | KMB Talebi:Talep Sahibi Bölüm (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Sahibi B_x00f6 |
| 172 | `KMB_x0020_Talebi_x003a_Proje_x00` | KMB Talebi:Proje_x00 | KMB Talebi:Proje Kodu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Kodu (W_ |
| 173 | `SIM_x0020_Q1` | SIM Q1 | SIM Q1 | Number | Evet |  |
| 174 | `SIM_x0020_Q2` | SIM Q2 | SIM Q2 | Number | Evet |  |
| 175 | `SIM_x0020_Q3` | SIM Q3 | SIM Q3 | Number | Evet |  |
| 176 | `SIM_x0020_Q4` | SIM Q4 | SIM Q4 | Number | Evet |  |
| 177 | `G_x0020_Q1` | G Q1 | G Q1 | Number | Hayır |  |
| 178 | `G_x0020_Q2` | G Q2 | G Q2 | Number | Hayır |  |
| 179 | `G_x0020_Q3` | G Q3 | G Q3 | Number | Hayır |  |
| 180 | `G_x0020_Q4` | G Q4 | G Q4 | Number | Hayır |  |
| 181 | `B_x0020_Q1` | B Q1 | B Q1 | Number | Hayır |  |
| 182 | `B_x0020_Q2` | B Q2 | B Q2 | Number | Hayır |  |
| 183 | `B_x0020_Q3` | B Q3 | B Q3 | Number | Hayır |  |
| 184 | `B_x0020_Q4` | B Q4 | B Q4 | Number | Hayır |  |
| 185 | `Efor_x0020_A_x00e7__x0131_klamas` | Efor Açıklamas | Efor Açıklaması | Note | Hayır |  |
| 186 | `Bu_x0020_efor_x0020_kayd_x0131_n` | Bu efor kaydın | Bu efor kaydının taahhüdü olmadan talep planlanabilir mi? | Choice | Hayır | mode=Dropdown Seçenekler: Planlanmaz; Planlanır |
| 187 | `KMB_x0020_Talebi_x003a_Gel_x002e` | KMB Talebi:Gel_x002e | KMB Talebi:Gel.DonemAdayTalepler | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Gel.DonemAdayTalepler |
| 188 | `Gelecek_x0020_D_x00f6_nem_x0020_` | Gelecek Dönem  | Gelecek Dönem Aday Talep | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Gel.DonemAdayTalepler |
| 189 | `Ba_x011f_lant_x0131_l_x0131__x00` | Bağlantılı_x00 | Bağlantılı Talep:Talep Kodu | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Title |
| 190 | `Ba_x011f_lant_x0131_l_x0131__x003` | Bağlantılı_x003 | Bağlantılı Talep:Talepten Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir3 |
| 191 | `Ba_x011f_lant_x0131_l_x0131__x004` | Bağlantılı_x004 | Bağlantılı Talep:Talep Sahibi Bölüm (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Sahibi B_x00f6 |
| 192 | `Anomali_x0020__x0130_stisna` | Anomali İstisna | Anomali İstisna | Boolean | Hayır |  |
| 193 | `KMB_x0020_Talebi_x003a_MP_x0020_` | KMB Talebi:MP  | KMB Talebi:MP Eforlama Kapsamında mı? (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=MP Eforlama Kapsam_x0 |
| 194 | `Ba_x011f_lant_x0131_l_x0131__x005` | Bağlantılı_x005 | Bağlantılı Talep:MP Eforlama Kapsamında mı? (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=MP Eforlama Kapsam_x0 |
| 195 | `KMB_x0020_Talebi_x003a_Proje_x000` | KMB Talebi:Proje_x000 | KMB Talebi:Proje Yöneticisi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Yöneticisi_x00 |
| 196 | `KMB_x0020_Talebi_x003a_Ana_x0020` | KMB Talebi:Ana_x0020 | KMB Talebi:Ana Talep Proje Kodu (LWT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Ana Talep Proje_x002 |
| 197 | `Proje_x0020_Kodu_x003a_Protokol_` | Proje Kodu:Protokol_ | Proje Kodu:Protokol Onay Tarihi (WD) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Protokol Onay Tarihi |
| 198 | `Proje_x0020_Kodu_x003a_Y_x00fc_r` | Proje Kodu:Yür | Proje Kodu:Yürürlükteki Protokol (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Yürürlükteki_x13 |
| 199 | `Kaynak_x0020_Talebi_x0020_Var_x0` | Kaynak Talebi Var_x0 | Kaynak Talebi Var mı? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 200 | `Kaynak_x0020_Unvan_x0131_` | Kaynak Unvanı | Kaynak Unvanı | Choice | Hayır | mode=Dropdown Seçenekler: Proje Yöneticisi; Developer; Mimar; İş Analisti; Ürün Yöneticisi; Test Uzmanı; Tasarımcı; Citizen Developer |
| 201 | `Kaynak_x0020_S_x00fc_resi` | Kaynak Süresi | Kaynak Süresi | Choice | Hayır | mode=Dropdown Seçenekler: Geçici; Kalıcı |
| 202 | `Kaynak_x0020_Tecr_x00fc_be_x0020` | Kaynak Tecrübe_x0020 | Kaynak Tecrübe Seviyesi | Choice | Hayır | mode=Dropdown Seçenekler: Tecrübeli; Orta Tecrübeli; Az Tecrübeli |
| 203 | `Kaynak_x0020_Yetkinlik_x0020_A_x` | Kaynak Yetkinlik A_x | Kaynak Yetkinlik Açıklaması | Text | Hayır |  |
| 204 | `Kaynak_x0020_Talebinde_x0020_Bul` | Kaynak Talebinde Bul | Kaynak Talebinde Bulunan | Text | Hayır |  |
| 205 | `Kaynak_x0020_Talebi_x0020_Nedeni` | Kaynak Talebi Nedeni | Kaynak Talebi Nedeni | Note | Hayır |  |
| 206 | `BaselineKontrol` | BaselineKontrol | BaselineKontrol | Calculated | Hayır | formula==Baseline=Baseline0 (sonuç: Text) |
| 207 | `Ba_x011f_lant_x0131_l_x0131__x006` | Bağlantılı_x006 | Bağlantılı Talep:Gel.DonemAdayTalepler | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Gel.DonemAdayTalepler |
| 208 | `KMB_x0020_Talebi_x003a_Kapsam_x0` | KMB Talebi:Kapsam_x0 | KMB Talebi:Kapsam Tipi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Kapsam Tipi (W |
| 209 | `Ba_x011f_lant_x0131_l_x0131__x007` | Bağlantılı_x007 | Bağlantılı Talep:KMB Öncelik Sırası | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=KMB Öncelik S_ |
| 210 | `Ba_x011f_lant_x0131_l_x0131__x008` | Bağlantılı_x008 | Bağlantılı Talep:Kapsam Tipi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Kapsam Tipi (W |
| 211 | `Ba_x011f_lant_x0131_l_x0131__x009` | Bağlantılı_x009 | Bağlantılı Talep:Jira Talep No | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep No |
| 212 | `Jira_x0020_Eforu_x0020_Girildi` | Jira Eforu Girildi | Jira Eforu Girildi | Boolean | Hayır |  |
| 213 | `Epic_x0020_A_x00e7__x0131_ld_x01` | Epic Açıld_x01 | Epic Açıldı | Boolean | Hayır |  |
| 214 | `Payda_x015f__x0020_Teslimat_x002` | Paydaş Teslimat_x002 | Paydaş Teslimat İstisna mı? | Boolean | Hayır |  |
| 215 | `KMB_x0020_Talebi_x003a_Ana_x00200` | KMB Talebi:Ana_x00200 | KMB Talebi:Ana Talep (CT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Ana Talep |
| 216 | `M_x00fc_d_x00fc_rl_x00fc_k_x0020` | Müdürlük_x0020 | Müdürlük MP Güncel | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Müdürlük_x00200 |
| 217 | `M_x00fc_d_x00fc_rl_x00fc_k_x003a` | Müdürlük_x003a | Müdürlük:Müdür/Ürün Yöneticisi | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Müdür/Üretim Takım Lideri |
| 218 | `M_x00fc_d_x00fc_rl_x00fc_k2` | Müdürlük2 | Müdürlük2 | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Müdürlük_x0020 |
| 219 | `Efor_x0020_Veren_x0020_Direkt_x0` | Efor Veren Direkt_x0 | Efor Veren Direktörlük | Text | Hayır | max=255 |
| 220 | `Sorumlu` | Sorumlu | Sorumlu | Text | Hayır | max=255 |
| 221 | `IK_x0020_Org_x002e__x0020_Efor_x` | IK Org. Efor_x | IK Org. Efor Veren Direktörlük | Text | Hayır | max=255 |
| 222 | `ID` | ID | ID | Counter | Hayır |  |
| 223 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 224 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 225 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 226 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 227 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 228 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 229 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 230 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 231 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 232 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 233 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 234 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 235 | `Order` | Order | Order | Number | Hayır | Gizli |
| 236 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 237 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 238 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 239 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 240 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 241 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 242 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 243 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 244 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 245 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 246 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 247 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 248 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 249 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 250 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 251 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 252 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 253 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 254 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 255 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 256 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 257 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 258 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 259 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 260 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 261 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 262 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 263 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 264 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 265 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 266 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 267 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 268 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 269 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Durumu` (Choice, RadioButtons):
  - Güncel
  - Sabit
- `Aşama Adı` (Choice, Dropdown):
  - Proje Yönetimi
  - Analiz
  - Teknik
  - Test
  - Product Owner
  - Geliştirme Takımı (Analist-Geliştirici)
  - Geliştirme Takımı (Test)
  - Destek Eforu
  - Kapsam/Hız Belirleme
  - Kalite/Konfigürasyon
  - Diğer
- `Kestirim Olgunluğu` (Choice, Dropdown):
  - Belirsiz
  - Kısmen Belirgin
  - Net
- `Kestirim Metodu` (Choice, Dropdown):
  - Delphi Yöntemi
  - Standart Bileşen Yöntemi
  - Benzerlik Yöntemi
  - İkili Mukayese Yöntemi
  - Diğer
- `Efor Taahhüt Durumu` (Choice, Dropdown):
  - Evet
  - Hayır
- `Taahhüt Verememe Nedeni` (Choice, Dropdown):
  - Kapasite doluluğu
  - Talep içeriği net değil
  - Paydaştan beklenti net değil
  - Dış firma bağımlılığı
  - Teknik bağımlılık
  - Yetkinlik eksikliği
  - Talepten vazgeçildi
  - Paydaş taahhüdü alınamadı
  - Diğer
  - PYS Otomatik Güncelleme
  - Geliştirme takımının taahhüt vermemesi
- `Yetkinlik 1` (Choice, Dropdown):
  - .Net
  - Agile Development
  - Android
  - Angular JS
  - API  REST
  - COBOL
  - Data Science
  - DB2
  - DevOps (CI/CD)
  - Diğer
  - IOS
  - Java
  - Javascript
  - Machine Learning
  - MCM
  - Microservices
  - MSSQL
  - PEGA
  - PL/SQL
  - Python
  - Rally
  - SOA  Service Oriented
  - Spring Boot
  - SQL
  - Test Automation (UI & Service)
  - Vue.js
  - WebMethods
- `Yetkinlik 2` (Choice, Dropdown):
  - .Net
  - Agile Development
  - Android
  - Angular JS
  - API  REST
  - COBOL
  - Data Science
  - DB2
  - DevOps (CI/CD)
  - Diğer
  - IOS
  - Java
  - Javascript
  - Machine Learning
  - MCM
  - Microservices
  - MSSQL
  - PEGA
  - PL/SQL
  - Python
  - Rally
  - SOA  Service Oriented
  - Spring Boot
  - SQL
  - Test Automation (UI & Service)
  - Vue.js
  - WebMethods
- `Yetkinlik 3` (Choice, Dropdown):
  - .Net
  - Agile Development
  - Android
  - Angular JS
  - API  REST
  - COBOL
  - Data Science
  - DB2
  - DevOps (CI/CD)
  - Diğer
  - IOS
  - Java
  - Javascript
  - Machine Learning
  - MCM
  - Microservices
  - MSSQL
  - PEGA
  - PL/SQL
  - Python
  - Rally
  - SOA  Service Oriented
  - Spring Boot
  - SQL
  - Test Automation (UI & Service)
  - Vue.js
  - WebMethods
- `Yetkinlik 4` (Choice, Dropdown):
  - .Net
  - Agile Development
  - Android
  - Angular JS
  - API  REST
  - COBOL
  - Data Science
  - DB2
  - DevOps (CI/CD)
  - Diğer
  - IOS
  - Java
  - Javascript
  - Machine Learning
  - MCM
  - Microservices
  - MSSQL
  - PEGA
  - PL/SQL
  - Python
  - Rally
  - SOA  Service Oriented
  - Spring Boot
  - SQL
  - Test Automation (UI & Service)
  - Vue.js
  - WebMethods
- `Efor Portföy Bilgisi` (Choice, Dropdown):
  - None
  - Teknik Zorunluluk
  - Yasal Zorunluluk
  - Finansal
  - İş Birimi ve Çevik
  - İşBirimi-NYDO ve Kurumsal Ödemeler
  - İşBirimi-Bireysel Pazarlama Çevik
  - İşBirimi-Ticari Bankacılık Deneyim Çevik
  - İşBirimi-KOBİ ve İşletme Çevik
  - İşBirimi-Çevik Otomasyon
  - İşBirimi-Dijital Bankacılık Deneyim Çevik
  - Stratejik-Geleceğin Dijital Müşteri Deneyimi
  - Stratejik-Ödeme Sistemlerinde Dönüşüm
  - Stratejik-Tarımda Dönüşüm
  - Stratejik-Sürdürülebilirlik
  - Stratejik-Kurum İçi Girişimcilik
  - Stratejik-Yeni Nesil Çalışma Modeli ve Çalışan Deneyimi
  - Stratejik-Bireysel Dijital Dönüşüm
  - Stratejik-Yapay Zeka
  - Stratejik-Şube Dijital Dönüşüm
  - Stratejik-Merkezi Operasyon Dönüşüm
  - Stratejik-Ticari Dijital Dönüşüm
  - Stratejik-Kripton
  - Dış Proje
- `Yıl` (Choice, Dropdown):
  - 2027
  - 2026
  - 2025
  - 2028
- `Bu efor kaydının taahhüdü olmadan talep planlanabilir mi?` (Choice, Dropdown):
  - Planlanmaz
  - Planlanır
- `Kaynak Talebi Var mı?` (Choice, Dropdown):
  - Evet
  - Hayır
- `Kaynak Unvanı` (Choice, Dropdown):
  - Proje Yöneticisi
  - Developer
  - Mimar
  - İş Analisti
  - Ürün Yöneticisi
  - Test Uzmanı
  - Tasarımcı
  - Citizen Developer
- `Kaynak Süresi` (Choice, Dropdown):
  - Geçici
  - Kalıcı
- `Kaynak Tecrübe Seviyesi` (Choice, Dropdown):
  - Tecrübeli
  - Orta Tecrübeli
  - Az Tecrübeli

---

<a id="liste-25"></a>
## 25. Teslimatlar

- **Entity type:** Teslimatlar1List
- **GUID:** c0fde360-7881-4ef6-93ff-8e04a7c438b1
- **URL:** http://pys.softtech/kby/Lists/Teslimatlar1
- **Kayıt sayısı:** 9565
- **Alan sayısı:** 202

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Tip` | Tip | Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Güncel; Sabit |
| 2 | `Proje_x0020_Kodu` | Proje Kodu | Proje Kodu | Lookup | Evet | hedef liste=Projeler, gösterilen alan=LinkTitleNoMenu |
| 3 | `Ana_x0020_Sorumlu_x0020_Direkt_x` | Ana Sorumlu Direkt_x | Ana Sorumlu Direktörlük | Lookup | Evet | hedef liste=Direktörlükler/Birimler, gösterilen alan=Aktif Direktörl_x00f |
| 4 | `Title` | Title | Teslimat | Text | Evet | max=15 |
| 5 | `Teslimat_x0020_Ad_x0131_` | Teslimat Adı | Teslimat Adı | Text | Evet | max=255 |
| 6 | `Teslimat_x0020_Portf_x00f6_y_x00` | Teslimat Portföy_x00 | Teslimat Portföy Bilgisi | Choice | Evet | mode=Dropdown Seçenekler: None; İş Birimi; Teknik Zorunluluk; Yasal Zorunluluk; Stratejik-Banka Performansının Artırılması; Stratejik-Çalışanlarımınız Geleceğinin Tasarlanması; Stratejik-Geleceğin Bankasının ve Müşteri Deneyiminin Tasarlanması; Stratejik-Ödeme Sistemlerinde Liderlik; Stratejik-Sürdürülebilirlik; Stratejik-Tarım, Finans ve Teknolojinin Birlikte Etkin Kullanılması; Stratejik-Bireysel Bankacılık Ürün Alanı; Stratejik-Bireysel Krediler Deneyim Çevik Alanı; Stratejik-Bireysel Pazarlama Çevik Alanı; Stratejik-Çevik Otomasyon Alanı; Stratejik-Dijital Bankacılık Deneyim Çevik Alanı; Stratejik-Geleceğin Dijital Müşteri Deneyimi; Stratejik-KOBİ ve İşletme Çevik Alanı; Stratejik-Ödeme Sistemlerinde Dönüşüm; Stratejik-Tarımda Dönüşüm; Stratejik-Ticari Bankacılık Deneyim Çevik Alanı; Stratejik-Yapay Zeka; Stratejik-Yeni Nesil Çalışma Modeli ve Çalışan Deneyimi |
| 7 | `Teslimat_x0020_Durumu` | Teslimat Durumu | Sağlık | Choice | Hayır | mode=Dropdown Seçenekler: Gri; Yeşil; Sarı; Turuncu; Kırmızı |
| 8 | `A_x015f_amas_x0131__x0020__x00280` | Aşaması _x00280 | Aşaması (PY) | Choice | Evet | mode=Dropdown Seçenekler: Planlanıyor; Başlamadı; Analiz; Tasarım; Geliştirme; Test-Entegrasyon; Test-Sistem; Test-Kabul; Sürüm; Pilot; Yaygınlaştırma; Yetkili Onayı: Tamamlandı; Yetkili Onayı: Askıda; İptal Edilecek; Karar Bekliyor |
| 9 | `Ba_x015f_lang_x0131__x00e7__x0020` | Başlangıç_x0020 | Başlangıç (Güncel) | DateTime | Evet | format=DateOnly |
| 10 | `Pilot_x0020__x0028_G_x00fc_ncel_` | Pilot (Güncel_ | Pilot/Prod (Güncel) | DateTime | Evet | format=DateOnly |
| 11 | `Yayg_x0131_nla_x015f_t_x0131_rma0` | Yaygınlaştırma0 | Yaygınlaşma Bitiş (Güncel) | DateTime | Evet | format=DateOnly |
| 12 | `Test_x0020_Ba_x015f_lang_x0131__0` | Test Başlangı_0 | Test Başlangıç Tarihi (Güncel) | DateTime | Hayır | format=DateOnly |
| 13 | `Test_x0020_Biti_x015f__x0020_Tar0` | Test Bitiş Tar0 | Test Bitiş Tarihi (Güncel) | DateTime | Hayır | format=DateOnly |
| 14 | `Test_x0020_Uzmanl_x0131_k_x0020_` | Test Uzmanlık  | Test Uzmanlık Alanı | MultiChoice | Hayır | mode=Multi Seçenekler: ADK; Bireysel; Ödemeler; Ticari; Kart; Süreç; Finansal |
| 15 | `Test_x0020_Eforu` | Test Eforu | Test Eforu | Number | Hayır |  |
| 16 | `Test_x0020_Eforu_x0020_Kestirim_` | Test Eforu Kestirim_ | Test Eforu Kestirim Dayanağı | Note | Hayır |  |
| 17 | `Par_x00e7_al_x0131__x0020_Test` | Parçalı Test | Parçalı Test | Choice | Hayır | mode=RadioButtons Seçenekler: Var; Yok |
| 18 | `Gecikme_x0020_Nedenleri` | Gecikme Nedenleri | Gecikme Nedenleri | Choice | Hayır | mode=Dropdown Seçenekler: Öncelik Değişikliği - Müşteri; Öncelik Değişikliği - Yasal/Teknik zorunluluk; Öncelik Değişikliği - Üst yönetim; Müşteri - Gereksinimlerin net olmaması / Yeni gereksinim iletilmesi; Müşteri - Gereksinimlerin geç iletilmesi; Müşteri - Müşteri KKT/pilot sürecinin uzaması; Bağımlılık - Dış firma; Bağımlılık - Test ekibi; Bağımlılık - Kamu kurumu servis sorunları; Bağımlılık - Banka ortam ve kurulum sorunları; Bağımlılık - Lansman/Lisans Süreçleri; Bağımlılık - Bağımlı projedeki öncelik değişikliği; Bağımlılık - Bağımlı projedeki ekip kaynaklı olmayan tarih değişikliği; Bağımlılık - KMK/Protokol Süreçleri; Ekip-Analiz/Tasarım kaynaklı eksiklikler; Ekip-Geliştirme kaynaklı eksiklikler; Ekip-Kaynak kapasitesinin azalması; Ekip-Planlama/Etki analizi kaynaklı eksiklikler |
| 19 | `Gecikme_x0020_A_x00e7__x0131_kla` | Gecikme Açıkla | Gecikme Açıklaması | Note | Hayır |  |
| 20 | `Master_x0020_Plan_x0020_Y_x0131_` | Master Plan Yı | Teslimat MP Yılı | Choice | Evet | mode=Dropdown Seçenekler: 2013; 2014; 2015; 2016; 2017; 2018; 2019; 2020; 2021; 2022; 2023; 2024; 2025; 2026 |
| 21 | `Taahh_x00fc_t_x0020_Veren_x0020_1` | Taahhüt Veren 1 | Taahhüt Veren Müdürlükler | LookupMulti | Hayır | hedef liste=Müdürlükler, gösterilen alan=Müdürlük_x0020 |
| 22 | `Gecikme_x0020__x0130_stisna_x002` | Gecikme İstisna_x002 | Gecikme İstisna mı? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 23 | `Teslimat_x0020_Efor_x0020_B_x00f` | Teslimat Efor B_x00f | Teslimat Efor Büyüklüğü (Eski) | Number | Hayır |  |
| 24 | `Softtech_x0020_Efor` | Softtech Efor | Softtech Efor | Number | Evet |  |
| 25 | `Banka_x0020_Efor` | Banka Efor | Banka Efor | Number | Evet |  |
| 26 | `D_x0131__x015f__x0020_kaynak_x00` | Dış kaynak_x00 | Dış Kaynak Efor | Number | Evet |  |
| 27 | `Teslimat_x0020__x00d6_teleme_x00` | Teslimat Öteleme_x00 | Teslimat Öteleme Gerekçe Açıklaması | Note | Hayır |  |
| 28 | `Teslimat_x0020_Ad_x0131__x0020__` | Teslimat Adı _ | Teslimat Adı (BL) | Text | Hayır | max=255 |
| 29 | `ProtokoldeGoster` | ProtokoldeGoster | ProtokoldeGoster | Text | Hayır | max=255 |
| 30 | `Teslimat_x0020_Efor_x0020_B_x00f0` | Teslimat Efor B_x00f0 | Teslimat Efor Büyüklüğü (BL) | Number | Hayır |  |
| 31 | `Teslimat_x0020__x0028_K_x0131_sa` | Teslimat (Kısa | Teslimat (Kısa) | Calculated | Hayır | formula==LEFT((TN),80)&"..." (sonuç: Text) |
| 32 | `A_x015f_amas_x0131_` | Aşaması | Aşaması | Choice | Evet | mode=Dropdown Seçenekler: İptal; İptal Edilecek; Karar Bekliyor; Başlamadı; Planlanıyor; Analiz; Tasarım; Geliştirme; Test-Entegrasyon; Test-Sistem; Test-Kabul; Sürüm; Pilot; Yaygınlaştırma; Tamamlandı; Askıda |
| 33 | `Ba_x015f_lang_x0131__x00e7__x002` | Başlangıç_x002 | Başlangıç (BL) | DateTime | Hayır | format=DateOnly |
| 34 | `Protokol_x0020_Pilot` | Protokol Pilot | Pilot/Prod (BL) | DateTime | Hayır | format=DateOnly |
| 35 | `Yayg_x0131_nla_x015f_t_x0131_rma` | Yaygınlaştırma | Yay. Bitiş (BL) | DateTime | Hayır | format=DateOnly |
| 36 | `Test_x0020_Ba_x015f_lang_x0131__` | Test Başlangı_ | Test Başlangıç Tarihi (BL) | DateTime | Hayır | format=DateOnly |
| 37 | `Test_x0020_Biti_x015f__x0020_Tar` | Test Bitiş Tar | Test Bitiş Tarihi (BL) | DateTime | Hayır | format=DateOnly |
| 38 | `Ger_x00e7_ekle_x015f_en_x0020_To` | Gerçekleşen To | --Gerçekleşen Toplam Efor | Text | Hayır | max=255 |
| 39 | `Durumu_x0020__x0028_C_x0029_` | Durumu (C) | Sağlık (C) | Calculated | Hayır | formula==Teslimat Durumu (sonuç: Text) |
| 40 | `A_x015f_amas_x0131__x0020__x0028` | Aşaması _x0028 | Aşaması (C) | Calculated | Hayır | formula==Aşaması (sonuç: Text) |
| 41 | `Gecikme_x0020_S_x00fc_resi` | Gecikme Süresi | Gecikme Süresi | Calculated | Hayır | formula==IF(AND(Yaygınlaştırma0<>"",Yaygınlaştırma<>""),IF(AND(TEXT(Yaygınlaştırma,"yyyy")=TEXT(Yaygınlaştırma0,"yyyy"),TEXT(Yaygınlaştırma,"mm")=TEXT(Yaygınlaştırma0,"mm")),0,Yaygınlaştırma0-Yaygınlaştırma)&",00","N/A") (sonuç: Text) |
| 42 | `Yayg_x0131_nla_x015f_t_x0131_rma2` | Yaygınlaştırma2 | Yaygınlaştırma Bitiş Ayı (Güncel) | Calculated | Hayır | formula==IF(Yaygınlaştırma0<>"",TEXT(Yaygınlaştırma0,"yyyy")&TEXT(Yaygınlaştırma0,"mm"),"190001") (sonuç: Number) |
| 43 | `Yayg_x0131_nla_x015f_t_x0131_rma1` | Yaygınlaştırma1 | Yaygınlaşma Bitiş Ayı (BL) | Calculated | Hayır | formula==IF(Yaygınlaştırma<>"",IF(AND(Aşaması="Tamamlandı",Yaygınlaştırma0<Yaygınlaştırma),TEXT(Yaygınlaştırma0,"yyyy")&TEXT(Yaygınlaştırma0,"mm"),TEXT(Yaygınlaştırma,"yyyy")&TEXT(Yaygınlaştırma,"mm")),IF(AND(ISBLANK(Yaygınlaştırma),Yaygınlaştırma0<>""),TEXT(Yaygınlaştırma0,"yyyy")&TEXT(Yaygınlaştırma0,"mm"),"190001")) (sonuç: Number) |
| 44 | `Protokol_x0020_Temmuz_x0020_hede` | Protokol Temmuz hede | Rapor Ayı Protokol Hedefinde Var mı? | Calculated | Hayır | formula==IF(AND(2019 Tüm_x0020="Evet",Yaygınlaştırma1>"190001",Yaygınlaştırma1<"202612"),"Evet","Hayır") (sonuç: Text) |
| 45 | `Tamamland_x0131__x0020_m_x0131__` | Tamamlandı mı_ | Tamamlandı mı? | Calculated | Hayır | formula==IF(AND(Aşaması="Tamamlandı",2019 Tüm_x0020="Evet"),"Evet","Hayır") (sonuç: Text) |
| 46 | `_x0032_017_x0027_de_x0020_tamaml` | 2017'de tamaml | 2020'de tamamlanacak mı? (Güncel) | Calculated | Hayır | formula==IF(AND(2019 Tüm_x0020="Evet",Yaygınlaştırma2>"190001",Yaygınlaştırma2<"202701"),"Evet","Hayır") (sonuç: Text) |
| 47 | `_x0032_017_x0027_de_x0020_tamaml0` | 2017'de tamaml0 | 2020'de tamamlanacak mı? (Baseline) | Calculated | Hayır | formula==IF(AND(2019 Tüm_x0020="Evet",Yaygınlaştırma1>"190001",Yaygınlaştırma1<"202701"),"Evet","Hayır") (sonuç: Text) |
| 48 | `Tamamlanma_x0020_Tarihi_x0020__x` | Tamamlanma Tarihi _x | Tamamlanma Tarihi (Kontrol) | DateTime | Hayır | format=DateOnly |
| 49 | `Teslimat_x0020_No` | Teslimat No | Teslimat No (Eski) | Text | Hayır | max=255 |
| 50 | `Proje_x0020_Y_x00f6_netim_x0020_` | Proje Yönetim  | --Proje Yönetim Modeli | Text | Hayır | max=255 |
| 51 | `Proje_x0020_2017_x0020_MP_x0020_` | Proje 2017 MP  | --Proje 2017 MP Dahil Mi | Text | Hayır | max=255 |
| 52 | `Teslimat_x0020_2017_x0020_MP_x00` | Teslimat 2017 MP_x00 | Teslimat 2020 Banka MP Dahil Mi | Calculated | Hayır | formula==IF(AND(Master Plan Yı="2026",Müşteri _x0028="KMB",AND(Aşaması<>"Askıda",Aşaması<>"Birleştirildi",Aşaması<>"İptal"),OR(Tip="Sabit",AND(Tip="Güncel",Yaygınlaştırma<>""))),"Evet","Hayır") (sonuç: Text) |
| 53 | `Gecikenlere_x0020_Dahil_x0020_mi` | Gecikenlere Dahil mi | Gecikenlere Dahil mi? | Calculated | Hayır | formula==IF(AND(Protokol Temmuz hede="Evet",Tamamlandı mı_="Hayır"),"Evet","Hayır") (sonuç: Text) |
| 54 | `Taahh_x00fc_t_x0020_Veren_x0020_` | Taahhüt Veren  | Taahhüt Veren Müdürlükler (Eski) | LookupMulti | Hayır | hedef liste=Müdürlükler-2018, gösterilen alan=Müdürlük_x0020 |
| 55 | `M_x00fc__x015f_teri_x0020__x0028` | Müşteri _x0028 | Müşteri (V) | Text | Hayır | max=50 |
| 56 | `Baseline_x0020_Tarihi_x0020__x00` | Baseline Tarihi _x00 | Baseline Tarihi (WD) | DateTime | Hayır | format=DateOnly |
| 57 | `A_x015f_amas_x0131__x0020__x00281` | Aşaması _x00281 | Yetkili İşlemi | Calculated | Hayır | formula==IF(IF(LEFT(Aşaması _x00280,14)="Yetkili Onayı:",RIGHT(Aşaması _x00280,LEN(Aşaması _x00280)-15),Aşaması _x00280)=Aşaması,"OK",IF(Aşaması="İptal","OK","Onay Bekliyor")) (sonuç: Text) |
| 58 | `Teslimat_x0020_Ana_x0020_Sorumlu` | Teslimat Ana Sorumlu | Teslimat Ana Sorumlu Direktörlük (WT) | Text | Hayır | max=255 |
| 59 | `TN` | TN | Teslimat No+Teslimat Adı | Calculated | Hayır | formula==Title&" - "&Teslimat Adı (sonuç: Text) |
| 60 | `_x00d6_nceki_x0020_A_x015f_amas_` | Önceki Aşamas_ | Önceki Aşaması | Choice | Hayır | mode=Dropdown Seçenekler: Yetkili Onayı: Tamamlandı; Yetkili Onayı: Askıda; İptal Edilecek; Karar Bekliyor; Başlamadı; Planlanıyor; Analiz; Tasarım; Geliştirme; Test-Entegrasyon; Test-Sistem; Test-Kabul; Sürüm; Pilot; Yaygınlaştırma; Birleştirildi; Askıda; İptal; Tamamlandı |
| 61 | `Pilota_x0020_Ge_x00e7_i_x015f__x` | Pilota Geçiş_x | Pilota Geçiş Tarihi | DateTime | Hayır | format=DateOnly |
| 62 | `Pilottan_x0020__x00c7__x0131_k_x` | Pilottan Çık_x | Pilottan Çıkış Tarihi | DateTime | Hayır | format=DateOnly |
| 63 | `_x0032_019_x0020_T_x00fc_m_x0020` | 2019 Tüm_x0020 | 2020 Tüm MP dahil mi? | Calculated | Hayır | formula==IF(AND(Master Plan Yı="2026",AND(Aşaması<>"Askıda",Aşaması<>"Birleştirildi",Aşaması<>"İptal"),OR(Tip="Sabit",AND(Tip="Güncel",Yaygınlaştırma<>""))),"Evet","Hayır") (sonuç: Text) |
| 64 | `Teslimat_x0020_Kodu_x0026_Ad_x01` | Teslimat Kodu&Ad_x01 | Teslimat Kodu&Adı | Calculated | Hayır | formula==Title&" - "&Teslimat Adı (sonuç: Text) |
| 65 | `Teslimat_x0020_Kritiklik_x0020_D` | Teslimat Kritiklik D | Teslimat Kritiklik Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Normal; Kritik |
| 66 | `Ka_x00e7__x0020_Kere_x0020_Basel` | Kaç Kere Basel | Kaç Kere Baseline Alındı? | Number | Hayır |  |
| 67 | `Teslimat_x0020_Ba_x015f_lang_x01` | Teslimat Başlang_x01 | Başlangıç (İlk BL) | Text | Hayır | max=255 |
| 68 | `Pilot_x002f_Prod_x0020__x0028__x` | Pilot/Prod (_x | Pilot/Prod (İlk BL) | Text | Hayır | max=255 |
| 69 | `Yay_x002e__x0020_Biti_x015f__x00` | Yay. Bitiş_x00 | Yay. Bitiş (İlk BL) | Text | Hayır | max=255 |
| 70 | `Teslimat_x0020_Hedeflenen_x0020_` | Teslimat Hedeflenen  | Teslimat Hedeflenen Kapsamı ile Kapandı mı? | Boolean | Hayır |  |
| 71 | `Teslimat_x0131_n_x0020_Kritik_x0` | Teslimatın Kritik_x0 | Teslimatın Kritik Deadline’ı Bulunuyor mu? | Boolean | Hayır |  |
| 72 | `BDCMPDahil` | BDCMPDahil | BDCMPDahil | Calculated | Hayır | formula==IF(AND(AND(Aşaması<>"Askıda",Aşaması<>"Birleştirildi",Aşaması<>"İptal"),OR(Tip="Sabit",AND(Tip="Güncel",Yaygınlaştırma<>""),Proje Yönetim ="AGILE",Proje Yönetim ="KANBAN")),"Evet","Hayır") (sonuç: Text) |
| 73 | `Teslimat_x0020_Efor_x0020_B_x00f1` | Teslimat Efor B_x00f1 | Teslimat Efor Büyüklüğü (WT) | Number | Hayır |  |
| 74 | `_x0130__x015f_tirak_x0020_Ba_x01` | İştirak Ba_x01 | İştirak Bağımlılığı | Choice | Hayır | mode=Dropdown Seçenekler: Yok; Ventures; Topkapı AŞ |
| 75 | `_x0130__x015f_tirak_x0020_Ba_x010` | İştirak Ba_x010 | İştirak Bağımlılık Açıklaması | Note | Hayır |  |
| 76 | `Teslimat_x0131_n_x0020_Verili_x0` | Teslimatın Verili_x0 | Teslimatın Tahsilat İlişkisi | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 77 | `_x00d6_teleme_x0020_Softtech_x00` | Öteleme Softtech_x00 | Öteleme Softtech'ten mi Kaynaklı? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 78 | `Tahsilat_x0020_Tutar_x0131_` | Tahsilat Tutarı | Tahsilat Tutarı | Currency | Hayır |  |
| 79 | `Teslimat_x0020__x00d6_teleme_x000` | Teslimat Öteleme_x000 | Teslimat Öteleme Gerekçesi | Choice | Hayır | mode=Dropdown Seçenekler: Öncelik Değişikliği - Müşteri; Öncelik Değişikliği - Yasal/Teknik zorunluluk; Öncelik Değişikliği - Üst yönetim; Müşteri - Gereksinimlerin net olmaması / Geç iletilmesi / Yeni gereksinim iletilmesi; Müşteri - Müşteri KKT/pilot sürecinin uzaması; Müşteri - Tasarım değişikliği ihtiyacı; Bağımlılık - Dış firma / Kamu Kurumu; Bağımlılık - Banka Geliştirme Ekipleri; Bağımlılık - Test ekibi; Bağımlılık - Banka ortam ve kurulum sorunları; Bağımlılık - Lansman/Lisans Süreçleri; Bağımlı Projedeki Öncelik Değişikliği - Müşteri; Bağımlı Projedeki Öncelik Değişikliği - Yasal/Teknik zorunluluk; Bağımlı Projedeki Öncelik Değişikliği - Üst yönetim; Bağımlı Projedeki Müşteri - Gereksinimlerin net olmaması / Geç iletilmesi / Yeni gereksinim iletilmesi; Bağımlı Projedeki Müşteri - Müşteri KKT/pilot sürecinin uzaması; Bağımlı Projedeki Müşteri - Tasarım değişikliği ihtiyacı; Bağımlı Projedeki Bağımlılık - Dış firma / Kamu Kurumu; Bağımlı Projedeki Bağımlılık - Banka Geliştirme Ekipleri; Bağımlı Projedeki Bağımlılık - Test ekibi; Bağımlı Projedeki Bağımlılık - Banka ortam ve kurulum sorunları; Bağımlı Projedeki Bağımlılık - Lansman/Lisans Süreçleri |
| 80 | `Deneyim_x0020_Tribe_x0027_da_x00` | Deneyim Tribe'da_x00 | Deneyim Tribe'da mı Yapılacak? | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 81 | `AskiyaAlinmaTarihi` | AskiyaAlinmaTarihi | AskiyaAlinmaTarihi | DateTime | Hayır | format=DateOnly |
| 82 | `AskidanAlinmaTarihi` | AskidanAlinmaTarihi | AskidanAlinmaTarihi | DateTime | Hayır | format=DateOnly |
| 83 | `Risk_x0020_Puanlama` | Risk Puanlama | Risk Puanlama | Choice | Hayır | mode=Dropdown Seçenekler: PYS’de Risk Yok – Öteleme Softtech Kaynaklı (%20); PYS’de Risk Var – Öteleme Softtech Kaynaklı (%15); PYS’de Risk Yok – Öteleme Softtech Kaynaklı Değil (%10); PYS’de Risk Var – Öteleme Softtech Kaynaklı Değil (puan kırılmayacak) |
| 84 | `Teslimat_x0020_Kapan_x0131__x015` | Teslimat Kapanı_x015 | Teslimat Kapanış Risk Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Risk Yok; Düşük Risk; Yüksek Risk; Kesin Kapatılamayacak; Ötelenme Planı Var; İptal Edilme/Askıya Alınma Planı Var |
| 85 | `Teslimat_x0020__x0130_ptal_x0020` | Teslimat İptal_x0020 | Teslimat İptal Tarihi (Kontrol) | DateTime | Hayır | format=DateOnly |
| 86 | `Teslimat_x0020_Kapan_x0131__x0150` | Teslimat Kapanı_x0150 | Teslimat Kapanış Risk Açıklama | Note | Hayır |  |
| 87 | `YHL_x0028_WT_x0029_` | YHL(WT) | YHL(WT) | Text | Hayır | max=255 |
| 88 | `PY_x0028_WT_x0029_` | PY(WT) | PY(WT) | Text | Hayır | max=255 |
| 89 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 90 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 91 | `LinkTitleNoMenu` | LinkTitleNoMenu | Teslimat | Computed | Hayır |  |
| 92 | `LinkTitle` | LinkTitle | Teslimat | Computed | Hayır |  |
| 93 | `LinkTitle2` | LinkTitle2 | Teslimat | Computed | Hayır | Gizli |
| 94 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 95 | `Proje_x0020_Kodu_x003a_Proje_x00` | Proje Kodu:Proje_x00 | Proje Adı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Adı |
| 96 | `Proje_x0020_Kodu_x003a_Proje_x000` | Proje Kodu:Proje_x000 | Proje Yöneticisi | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi |
| 97 | `Proje_x0020_Kodu_x003a_Durum_x00` | Proje Kodu:Durum_x00 | Proje Durumu | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Durum (C) |
| 98 | `Ana_x0020_Sorumlu_x0020_Direkt_x1` | Ana Sorumlu Direkt_x1 | GMY | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=GMY (T) |
| 99 | `Ana_x0020_Sorumlu_x0020_Direkt_x3` | Ana Sorumlu Direkt_x3 | Softtech/BT | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=SoftTech/BT |
| 100 | `Proje_x0020_Kodu_x003a_M_x00fc__` | Proje Kodu:Mü_ | Müşteri | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Müşteri |
| 101 | `Teslimat` | Teslimat | WF-Teslimat-Baseline | WorkflowStatus | Hayır |  |
| 102 | `Teslimat0` | Teslimat0 | WF-Teslimat-Kontrol | WorkflowStatus | Hayır |  |
| 103 | `Proje_x0020_Kodu_x003a_Y_x00f6_n` | Proje Kodu:Yön | Proje Yönetim Modeli (L) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Yönetim Modeli_x0020 |
| 104 | `ProjeY_x00f6_n` | ProjeYön | Proje Yönetim Modeli | WorkflowStatus | Hayır |  |
| 105 | `Ba_x011f_l_x0131__x0020_Kazan_x0` | Bağlı Kazan_x0 | Bağlı Kazanım Sayısı | Lookup | Hayır | hedef liste=Kazanımlar, gösterilen alan=Teslimat |
| 106 | `Ana_x0020_Sorumlu_x0020_Direkt_x0` | Ana Sorumlu Direkt_x0 | Ana Sorumlu Direktörlük:Yetkinlik Hattı Lideri  (WT) | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Portföy Yöneti |
| 107 | `Proje_x0020_Kodu_x003a_Biti_x015` | Proje Kodu:Biti_x015 | Proje Kodu:Bitiş (Plan/Gerçek) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=MP Baseline Biti_x01 |
| 108 | `Proje_x0020_Kodu_x003a_Biti_x0150` | Proje Kodu:Biti_x0150 | Proje Kodu:Bitiş (Protokol) (WD) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Bitiş Tarihi _ |
| 109 | `Proje_x0020_Kodu_x003a_Ba_x015f_` | Proje Kodu:Baş | Proje Kodu:Başlangıç (Plan) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=MP Baseline Ba_x015f |
| 110 | `Proje_x0020_Kodu_x003a_Ba_x015f_0` | Proje Kodu:Baş0 | Proje Kodu:Başlangıç (Protokol) (WD) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Başlangıç_x0020 |
| 111 | `Ana_x0020_Sorumlu_x0020_Direkt_x2` | Ana Sorumlu Direkt_x2 | Ana Sorumlu Direktörlük:Direktör/Birim Müdürü | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=Direktör/Birim_x00200 |
| 112 | `Ana_x0020_Sorumlu_x0020_Direkt_x4` | Ana Sorumlu Direkt_x4 | Ana Sorumlu Direktörlük:E-Posta | Lookup | Hayır | hedef liste=Direktörlükler/Birimler, gösterilen alan=E-posta |
| 113 | `Softtech_x0020_Efor_x0020__x0028` | Softtech Efor _x0028 | Softtech Efor (BL) | Number | Hayır |  |
| 114 | `Banka_x0020_Efor_x0020__x0028_BL` | Banka Efor (BL | Banka Efor (BL) | Number | Hayır |  |
| 115 | `D_x0131__x015f__x0020_Kaynak_x000` | Dış Kaynak_x000 | Dış Kaynak Efor (BL) | Number | Hayır |  |
| 116 | `Teslimat_x0020_Efor_x0020_B_x00f2` | Teslimat Efor B_x00f2 | Teslimat Efor Büyüklüğü | Calculated | Hayır | formula==Banka Efor+Dış kaynak_x00+Softtech Efor (sonuç: Number) |
| 117 | `Karne_x0020_D_x00fc__x015f__x00f` | Karne Düş_x00f | Karne Düşüş Oranı (%) | Number | Hayır |  |
| 118 | `OtelemeGerekcesiOld` | OtelemeGerekcesiOld | OtelemeGerekcesiOld | Text | Hayır | max=255 |
| 119 | `GecikmeNedenleriOld` | GecikmeNedenleriOld | GecikmeNedenleriOld | Text | Hayır | max=255 |
| 120 | `_x00c7_eyreklik_x002f_Esnek_x002` | Çeyreklik/Esnek_x002 | Çeyreklik/Esnek Teslimat | Choice | Hayır | mode=RadioButtons Seçenekler: Evet; Hayır |
| 121 | `Proje_x0020_Biti_x015f__x0020_Ta` | Proje Bitiş Ta | Proje Bitiş Tarihi (Plan/Gerçek) (WT) | DateTime | Hayır | format=DateOnly |
| 122 | `Null_x002d_Date` | Null-Date | Null-Date | DateTime | Hayır | format=DateOnly |
| 123 | `Yay_x002e__x0020_Biti_x015f__x000` | Yay. Bitiş_x000 | Yay. Bitiş (BL) Önceki | DateTime | Hayır | format=DateOnly |
| 124 | `_x0130_li_x015f_kili_x0020_Talep` | İlişkili Talep | İlişkili Talep | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Kodu &_x |
| 125 | `Aktif_x0020_Teslimat` | Aktif Teslimat | Aktif Teslimat | Calculated | Hayır | formula==IF(Master Plan Yı>"2022",Teslimat Kodu&Ad_x01,"") (sonuç: Text) |
| 126 | `_x0130_li_x015f_kili_x0020_Talep0` | İlişkili Talep0 | İlişkili Talep (WT) | Text | Hayır |  |
| 127 | `Proje_x0020_Kodu_x003a_Biti_x0151` | Proje Kodu:Biti_x0151 | Proje Kodu:Bitiş (Plan/Gerçek) (BL) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Bitiş (Plan_x0 |
| 128 | `Proje_x0020_Kodu_x003a_Master_x0` | Proje Kodu:Master_x0 | Proje Kodu:Master Plan Yılı (BL) (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Master Plan Yı |
| 129 | `Proje_x0020_Kodu_x003a_Y_x00fc_r` | Proje Kodu:Yür | Proje Kodu:Yürürlükteki Protokol (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Yürürlükteki_x13 |
| 130 | `OnayBekliyor` | OnayBekliyor | OnayBekliyor | Boolean | Hayır |  |
| 131 | `_x0130_li_x015f_kili_x0020_Talep1` | İlişkili Talep1 | İlişkili Talep:Talep Sahibi Bölüm (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talep Sahibi B_x00f6 |
| 132 | `Proje_x0020_Kodu_x003a_Proje_x001` | Proje Kodu:Proje_x001 | Proje Kodu:Proje Sahibi Bölüm (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Sahibi B_x00f60 |
| 133 | `Teslimat_x0020_Ask_x0131_ya_x002` | Teslimat Askıya_x002 | Teslimat Askıya Alınma Gerekçe Açıklaması | Text | Hayır | max=255 |
| 134 | `_x0130_ptal_x0020_Gerek_x00e7_e_` | İptal Gerekçe_ | İptal Gerekçe Açıklaması | Text | Hayır | max=255 |
| 135 | `Ocak_x0020_ay_x0131_nda_x0020_s_` | Ocak ayında s_ | Ocak ayında sürüm ihtiyacı var mı? | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır; İstisna |
| 136 | `S_x00fc_r_x00fc_m_x0020_Tarihi` | Sürüm Tarihi | Sürüm Tarihi | DateTime | Hayır | format=DateOnly |
| 137 | `_x0130_li_x015f_kili_x0020_Talep2` | İlişkili Talep2 | İlişkili Talep Sahibi Bölüm (WT) | Text | Hayır | max=255 |
| 138 | `Proje_x0020_Kodu_x003a_Talep_x00` | Proje Kodu:Talep_x00 | Proje Kodu:Talep Kodu (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Talep Kodu (WT |
| 139 | `Protokolle_x0020__x00d6_telendi` | Protokolle Ötelendi | Protokolle Ötelendi | Choice | Hayır | mode=Dropdown Seçenekler: Evet; Hayır |
| 140 | `Proje_x0020_Kodu_x0020__x0028_WT` | Proje Kodu (WT | Proje Kodu (WT) | Text | Hayır | max=255 |
| 141 | `_x0130_li_x015f_kili_x0020_Talep3` | İlişkili Talep3 | İlişkili Talep:Kapsam Tipi (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Kapsam Tipi (W |
| 142 | `_x0130_li_x015f_kili_x0020_Talep4` | İlişkili Talep4 | İlişkili Talep:Portföy (BL) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Portföy (BL_x0 |
| 143 | `_x0130_li_x015f_kili_x0020_Talep5` | İlişkili Talep5 | İlişkili Talep:Proje Program Adı (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Program Ad_x01 |
| 144 | `A_x00e7__x0131_k_x0020_Teslimatl` | Açık Teslimatl | Açık Teslimatlar | Calculated | Hayır | formula==IF(OR(Aşaması="Tamamlandı",Aşaması="İptal",Aşaması="Birleştirildi"),"",Title) (sonuç: Text) |
| 145 | `Ba_x011f__x0131_ml_x0131__x0020_` | Bağımlı  | Bağımlı Proje | LookupMulti | Hayır | hedef liste=Projeler, gösterilen alan=Aktif Proje |
| 146 | `_x0130_li_x015f_kili_x0020_Talep6` | İlişkili Talep6 | İlişkili Talep:Proje Kodu (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Proje Kodu (W_ |
| 147 | `_x0130_li_x015f_kili_x0020_Talep7` | İlişkili Talep7 | İlişkili Talep:Talepten Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=KMB Talepleri, gösterilen alan=Talepten Sorumlu Dir3 |
| 148 | `Proje_x0020_Kodu_x003a_Ana_x0020` | Proje Kodu:Ana_x0020 | Proje Kodu:Ana Sorumlu Direktörlük (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Sorumlu Direkt_x5 |
| 149 | `Proje_x0020_Kodu_x003a_Proje_x002` | Proje Kodu:Proje_x002 | Proje Kodu:Proje Yöneticisi E-Posta (WT) | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Proje Yöneticisi_x001 |
| 150 | `Denetim` | Denetim | Denetim | Choice | Hayır | mode=Dropdown Seçenekler: Sermaye |
| 151 | `ID` | ID | ID | Counter | Hayır |  |
| 152 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 153 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 154 | `Created` | Created | Created | DateTime | Hayır |  |
| 155 | `Author` | Author | Created By | User | Hayır |  |
| 156 | `Editor` | Editor | Modified By | User | Hayır |  |
| 157 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 158 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 159 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 160 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 161 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 162 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 163 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 164 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 165 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 166 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 167 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 168 | `Order` | Order | Order | Number | Hayır | Gizli |
| 169 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 170 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 171 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 172 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 173 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 174 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 175 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 176 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 177 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 178 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 179 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 180 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 181 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 182 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 183 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 184 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 185 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 186 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 187 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 188 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 189 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 190 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 191 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 192 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 193 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 194 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 195 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 196 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 197 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 198 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 199 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 200 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 201 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 202 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Durumu` (Choice, Dropdown):
  - Güncel
  - Sabit
- `Teslimat Portföy Bilgisi` (Choice, Dropdown):
  - None
  - İş Birimi
  - Teknik Zorunluluk
  - Yasal Zorunluluk
  - Stratejik-Banka Performansının Artırılması
  - Stratejik-Çalışanlarımınız Geleceğinin Tasarlanması
  - Stratejik-Geleceğin Bankasının ve Müşteri Deneyiminin Tasarlanması
  - Stratejik-Ödeme Sistemlerinde Liderlik
  - Stratejik-Sürdürülebilirlik
  - Stratejik-Tarım, Finans ve Teknolojinin Birlikte Etkin Kullanılması
  - Stratejik-Bireysel Bankacılık Ürün Alanı
  - Stratejik-Bireysel Krediler Deneyim Çevik Alanı
  - Stratejik-Bireysel Pazarlama Çevik Alanı
  - Stratejik-Çevik Otomasyon Alanı
  - Stratejik-Dijital Bankacılık Deneyim Çevik Alanı
  - Stratejik-Geleceğin Dijital Müşteri Deneyimi
  - Stratejik-KOBİ ve İşletme Çevik Alanı
  - Stratejik-Ödeme Sistemlerinde Dönüşüm
  - Stratejik-Tarımda Dönüşüm
  - Stratejik-Ticari Bankacılık Deneyim Çevik Alanı
  - Stratejik-Yapay Zeka
  - Stratejik-Yeni Nesil Çalışma Modeli ve Çalışan Deneyimi
- `Sağlık` (Choice, Dropdown):
  - Gri
  - Yeşil
  - Sarı
  - Turuncu
  - Kırmızı
- `Aşaması (PY)` (Choice, Dropdown):
  - Planlanıyor
  - Başlamadı
  - Analiz
  - Tasarım
  - Geliştirme
  - Test-Entegrasyon
  - Test-Sistem
  - Test-Kabul
  - Sürüm
  - Pilot
  - Yaygınlaştırma
  - Yetkili Onayı: Tamamlandı
  - Yetkili Onayı: Askıda
  - İptal Edilecek
  - Karar Bekliyor
- `Test Uzmanlık Alanı` (MultiChoice, checkbox/multi):
  - ADK
  - Bireysel
  - Ödemeler
  - Ticari
  - Kart
  - Süreç
  - Finansal
- `Parçalı Test` (Choice, RadioButtons):
  - Var
  - Yok
- `Gecikme Nedenleri` (Choice, Dropdown):
  - Öncelik Değişikliği - Müşteri
  - Öncelik Değişikliği - Yasal/Teknik zorunluluk
  - Öncelik Değişikliği - Üst yönetim
  - Müşteri - Gereksinimlerin net olmaması / Yeni gereksinim iletilmesi
  - Müşteri - Gereksinimlerin geç iletilmesi
  - Müşteri - Müşteri KKT/pilot sürecinin uzaması
  - Bağımlılık - Dış firma
  - Bağımlılık - Test ekibi
  - Bağımlılık - Kamu kurumu servis sorunları
  - Bağımlılık - Banka ortam ve kurulum sorunları
  - Bağımlılık - Lansman/Lisans Süreçleri
  - Bağımlılık - Bağımlı projedeki öncelik değişikliği
  - Bağımlılık - Bağımlı projedeki ekip kaynaklı olmayan tarih değişikliği
  - Bağımlılık - KMK/Protokol Süreçleri
  - Ekip-Analiz/Tasarım kaynaklı eksiklikler
  - Ekip-Geliştirme kaynaklı eksiklikler
  - Ekip-Kaynak kapasitesinin azalması
  - Ekip-Planlama/Etki analizi kaynaklı eksiklikler
- `Teslimat MP Yılı` (Choice, Dropdown):
  - 2013
  - 2014
  - 2015
  - 2016
  - 2017
  - 2018
  - 2019
  - 2020
  - 2021
  - 2022
  - 2023
  - 2024
  - 2025
  - 2026
- `Gecikme İstisna mı?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Aşaması` (Choice, Dropdown):
  - İptal
  - İptal Edilecek
  - Karar Bekliyor
  - Başlamadı
  - Planlanıyor
  - Analiz
  - Tasarım
  - Geliştirme
  - Test-Entegrasyon
  - Test-Sistem
  - Test-Kabul
  - Sürüm
  - Pilot
  - Yaygınlaştırma
  - Tamamlandı
  - Askıda
- `Önceki Aşaması` (Choice, Dropdown):
  - Yetkili Onayı: Tamamlandı
  - Yetkili Onayı: Askıda
  - İptal Edilecek
  - Karar Bekliyor
  - Başlamadı
  - Planlanıyor
  - Analiz
  - Tasarım
  - Geliştirme
  - Test-Entegrasyon
  - Test-Sistem
  - Test-Kabul
  - Sürüm
  - Pilot
  - Yaygınlaştırma
  - Birleştirildi
  - Askıda
  - İptal
  - Tamamlandı
- `Teslimat Kritiklik Durumu` (Choice, Dropdown):
  - Normal
  - Kritik
- `İştirak Bağımlılığı` (Choice, Dropdown):
  - Yok
  - Ventures
  - Topkapı AŞ
- `Teslimatın Tahsilat İlişkisi` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Öteleme Softtech'ten mi Kaynaklı?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Teslimat Öteleme Gerekçesi` (Choice, Dropdown):
  - Öncelik Değişikliği - Müşteri
  - Öncelik Değişikliği - Yasal/Teknik zorunluluk
  - Öncelik Değişikliği - Üst yönetim
  - Müşteri - Gereksinimlerin net olmaması / Geç iletilmesi / Yeni gereksinim iletilmesi
  - Müşteri - Müşteri KKT/pilot sürecinin uzaması
  - Müşteri - Tasarım değişikliği ihtiyacı
  - Bağımlılık - Dış firma / Kamu Kurumu
  - Bağımlılık - Banka Geliştirme Ekipleri
  - Bağımlılık - Test ekibi
  - Bağımlılık - Banka ortam ve kurulum sorunları
  - Bağımlılık - Lansman/Lisans Süreçleri
  - Bağımlı Projedeki Öncelik Değişikliği - Müşteri
  - Bağımlı Projedeki Öncelik Değişikliği - Yasal/Teknik zorunluluk
  - Bağımlı Projedeki Öncelik Değişikliği - Üst yönetim
  - Bağımlı Projedeki Müşteri - Gereksinimlerin net olmaması / Geç iletilmesi / Yeni gereksinim iletilmesi
  - Bağımlı Projedeki Müşteri - Müşteri KKT/pilot sürecinin uzaması
  - Bağımlı Projedeki Müşteri - Tasarım değişikliği ihtiyacı
  - Bağımlı Projedeki Bağımlılık - Dış firma / Kamu Kurumu
  - Bağımlı Projedeki Bağımlılık - Banka Geliştirme Ekipleri
  - Bağımlı Projedeki Bağımlılık - Test ekibi
  - Bağımlı Projedeki Bağımlılık - Banka ortam ve kurulum sorunları
  - Bağımlı Projedeki Bağımlılık - Lansman/Lisans Süreçleri
- `Deneyim Tribe'da mı Yapılacak?` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Risk Puanlama` (Choice, Dropdown):
  - PYS’de Risk Yok – Öteleme Softtech Kaynaklı (%20)
  - PYS’de Risk Var – Öteleme Softtech Kaynaklı (%15)
  - PYS’de Risk Yok – Öteleme Softtech Kaynaklı Değil (%10)
  - PYS’de Risk Var – Öteleme Softtech Kaynaklı Değil (puan kırılmayacak)
- `Teslimat Kapanış Risk Durumu` (Choice, Dropdown):
  - Risk Yok
  - Düşük Risk
  - Yüksek Risk
  - Kesin Kapatılamayacak
  - Ötelenme Planı Var
  - İptal Edilme/Askıya Alınma Planı Var
- `Çeyreklik/Esnek Teslimat` (Choice, RadioButtons):
  - Evet
  - Hayır
- `Ocak ayında sürüm ihtiyacı var mı?` (Choice, Dropdown):
  - Evet
  - Hayır
  - İstisna
- `Protokolle Ötelendi` (Choice, Dropdown):
  - Evet
  - Hayır
- `Denetim` (Choice, Dropdown):
  - Sermaye

---

<a id="liste-26"></a>
## 26. Uygulama Portföyü

- **Entity type:** UygulamaPortfoyuList
- **GUID:** b2e4dd8e-7943-405a-8466-64cf7d249a3a
- **URL:** http://pys.softtech/kby/Lists/UygulamaPortfoyu
- **Kayıt sayısı:** 1104
- **Alan sayısı:** 70

| # | Internal Name | Çözümlü Ad | Görünen Ad | Tip | Zorunlu | Detay |
|---|---------------|------------|------------|-----|---------|-------|
| 1 | `Title` | Title | Uygulama Kodu | Text | Evet | max=255 |
| 2 | `Uygulama_x0020_Ad_x0131_` | Uygulama Adı | Uygulama Adı | Text | Evet | max=255 |
| 3 | `_x00dc_r_x00fc_n_x0020_Kodu_x002` | Ürün Kodu_x002 | Ürün Kodu - Adı | Lookup | Hayır | hedef liste=Ürün Listesi, gösterilen alan=Ürün Kodu_x002 |
| 4 | `Uygulama_x0020_Linki` | Uygulama Linki | Alfabet Linki | Calculated | Hayır | formula=="<a href='http://genom.isbank/Alfabet/ExternalAccess.aspx?AccessType=ExternalAccess&UserType=Named&Profile=Viewer&BaseClassName=Application&Key_ISB_ARISIdentifier="&Title&"&CID=1033&alfa_ess=true' target='_blank'>Alfabet Linki</a>" (sonuç: Number) |
| 5 | `Teknik_x0020__x0130_lgili_x0020_2` | Teknik İlgili 2 | Teknik İlgili Müdürlük/Birim | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Title |
| 6 | `ContentTypeId` | ContentTypeId | Content Type ID | ContentTypeId | Hayır | Gizli |
| 7 | `_ModerationComments` | _ModerationComments | Approver Comments | Note | Hayır | Gizli |
| 8 | `LinkTitleNoMenu` | LinkTitleNoMenu | Uygulama Kodu | Computed | Hayır |  |
| 9 | `LinkTitle` | LinkTitle | Uygulama Kodu | Computed | Hayır |  |
| 10 | `LinkTitle2` | LinkTitle2 | Uygulama Kodu | Computed | Hayır | Gizli |
| 11 | `File_x0020_Type` | File Type | File Type | Text | Hayır | Gizli |
| 12 | `_x0130_lgili_x0020_Proje_x0020_S` | İlgili Proje S | İlgili Proje Sayısı | Lookup | Hayır | hedef liste=Projeler, gösterilen alan=Ana Uygulama Kodu |
| 13 | `Teknik_x0020__x0130_lgili_x0020_3` | Teknik İlgili 3 | Teknik İlgili Müdürlük/Birim Kodu | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Kod |
| 14 | `Teknik_x0020__x0130_lgili_x0020_` | Teknik İlgili  | Teknik İlgili Müdür/Müdür Yrd. | Lookup | Hayır | hedef liste=Müdürlükler, gösterilen alan=Müdür |
| 15 | `Durumu` | Durumu | Durumu | Choice | Hayır | mode=Dropdown Seçenekler: Aktif; Emekli |
| 16 | `UK_x0020_Kodu_x0026_Ad_x0131_` | UK Kodu&Adı | UK Kodu&Adı | Calculated | Hayır | formula==Title&" - "&Uygulama Adı (sonuç: Text) |
| 17 | `UK_x0020_Kodu_x0020__x002d__x002` | UK Kodu -_x002 | UK Kodu - Adı | Text | Hayır | max=255 |
| 18 | `WFUygula` | WFUygula | WF_UygulamaPortföyü | WorkflowStatus | Hayır |  |
| 19 | `ID` | ID | ID | Counter | Hayır |  |
| 20 | `ContentType` | ContentType | Content Type | Computed | Hayır |  |
| 21 | `Modified` | Modified | Modified | DateTime | Hayır |  |
| 22 | `Created` | Created | Created | DateTime | Hayır |  |
| 23 | `Author` | Author | Created By | User | Hayır |  |
| 24 | `Editor` | Editor | Modified By | User | Hayır |  |
| 25 | `_HasCopyDestinations` | _HasCopyDestinations | Has Copy Destinations | Boolean | Hayır | Gizli |
| 26 | `_CopySource` | _CopySource | Copy Source | Text | Hayır | Gizli |
| 27 | `owshiddenversion` | owshiddenversion | owshiddenversion | Integer | Hayır | Gizli |
| 28 | `WorkflowVersion` | WorkflowVersion | Workflow Version | Integer | Hayır | Gizli |
| 29 | `_UIVersion` | _UIVersion | UI Version | Integer | Hayır | Gizli |
| 30 | `_UIVersionString` | _UIVersionString | Version | Text | Hayır |  |
| 31 | `Attachments` | Attachments | Attachments | Attachments | Hayır |  |
| 32 | `_ModerationStatus` | _ModerationStatus | Approval Status | ModStat | Hayır | Gizli |
| 33 | `Edit` | Edit | Edit | Computed | Hayır |  |
| 34 | `SelectTitle` | SelectTitle | Select | Computed | Hayır | Gizli |
| 35 | `InstanceID` | InstanceID | Instance ID | Integer | Hayır | Gizli |
| 36 | `Order` | Order | Order | Number | Hayır | Gizli |
| 37 | `GUID` | GUID | GUID | Guid | Hayır | Gizli |
| 38 | `WorkflowInstanceID` | WorkflowInstanceID | Workflow Instance ID | Guid | Hayır | Gizli |
| 39 | `FileRef` | FileRef | URL Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FullUrl; Gizli |
| 40 | `FileDirRef` | FileDirRef | Path | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=DirName; Gizli |
| 41 | `Last_x0020_Modified` | Last Modified | Modified | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeLastModified; Gizli |
| 42 | `Created_x0020_Date` | Created Date | Created | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=TimeCreated; Gizli |
| 43 | `FSObjType` | FSObjType | Item Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FSType; Gizli |
| 44 | `SortBehavior` | SortBehavior | Sort Type | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SortBehavior; Gizli |
| 45 | `PermMask` | PermMask | Effective Permissions Mask | Computed | Hayır | Gizli |
| 46 | `FileLeafRef` | FileLeafRef | Name | File | Hayır | Gizli |
| 47 | `UniqueId` | UniqueId | Unique Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=UniqueId; Gizli |
| 48 | `SyncClientId` | SyncClientId | Client Id | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=SyncClientId; Gizli |
| 49 | `ProgId` | ProgId | ProgId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ProgId; Gizli |
| 50 | `ScopeId` | ScopeId | ScopeId | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ScopeId; Gizli |
| 51 | `HTML_x0020_File_x0020_Type` | HTML File Type | HTML File Type | Computed | Hayır | Gizli |
| 52 | `_EditMenuTableStart` | _EditMenuTableStart | Edit Menu Table Start | Computed | Hayır | Gizli |
| 53 | `_EditMenuTableStart2` | _EditMenuTableStart2 | Edit Menu Table Start | Computed | Hayır | Gizli |
| 54 | `_EditMenuTableEnd` | _EditMenuTableEnd | Edit Menu Table End | Computed | Hayır | Gizli |
| 55 | `LinkFilenameNoMenu` | LinkFilenameNoMenu | Name | Computed | Hayır | Gizli |
| 56 | `LinkFilename` | LinkFilename | Name | Computed | Hayır | Gizli |
| 57 | `LinkFilename2` | LinkFilename2 | Name | Computed | Hayır | Gizli |
| 58 | `DocIcon` | DocIcon | Type | Computed | Hayır |  |
| 59 | `ServerUrl` | ServerUrl | Server Relative URL | Computed | Hayır | Gizli |
| 60 | `EncodedAbsUrl` | EncodedAbsUrl | Encoded Absolute URL | Computed | Hayır | Gizli |
| 61 | `BaseName` | BaseName | File Name | Computed | Hayır | Gizli |
| 62 | `MetaInfo` | MetaInfo | Property Bag | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=MetaInfo; Gizli |
| 63 | `_Level` | _Level | Level | Integer | Hayır | Gizli |
| 64 | `_IsCurrentVersion` | _IsCurrentVersion | Is Current Version | Boolean | Hayır | Gizli |
| 65 | `ItemChildCount` | ItemChildCount | Item Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ItemChildCount |
| 66 | `FolderChildCount` | FolderChildCount | Folder Child Count | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=FolderChildCount |
| 67 | `Restricted` | Restricted | Restricted | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=Restricted; Gizli |
| 68 | `ContentVersion` | ContentVersion | $Resources:core,Content_Version; | Lookup | Hayır | hedef liste=(system) Site Design Gallery, gösterilen alan=ContentVersion; Gizli |
| 69 | `AppAuthor` | AppAuthor | App Created By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |
| 70 | `AppEditor` | AppEditor | App Modified By | Lookup | Hayır | hedef liste=(system) App Principals, gösterilen alan=Title |

**Choice seçenekleri:**

- `Durumu` (Choice, Dropdown):
  - Aktif
  - Emekli

---

