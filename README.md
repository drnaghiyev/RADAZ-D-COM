# RADAZ DICOM Viewer

RADAZ Windows kompüterlərində və Android planşetlərində DICOM görüntülərini açmaq, ölçmək, müqayisə etmək və paylaşmaq üçün Azərbaycan dilində iş sahəsidir.

[**Yükləmə səhifəsi**](https://radaz.space/yukle) · [Son buraxılış](https://github.com/drnaghiyev/RADAZ-D-COM/releases/latest) · [Bütün buraxılışlar](https://github.com/drnaghiyev/RADAZ-D-COM/releases)

[Sümük yaşı və Gaskin atlası](#sümük-yaşı-və-gaskin-atlası) · [Gündəlik istifadə](#gündəlik-istifadə) · [RADAZ Server](#radaz-server) · [Buraxılış tarixçəsi](#buraxılış-tarixçəsi)

## Quraşdırma faylları

| Hansı cihaz üçün? | Versiya | Yükləmə |
| --- | --- | --- |
| Həkim kompüteri · Windows 10/11, 64 bit | [0.2.140](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.140) | [Windows üçün Setup](https://radaz.space/download) |
| Planşet · Android 8 və daha yeni | [0.2.140-tablet.1](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.140) | [Android üçün APK](https://radaz.space/download/android) |
| Klinikanın Windows serveri | [0.2.140](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.140) | [RADAZ Server üçün ayrıca Setup](https://github.com/drnaghiyev/RADAZ-D-COM/releases/download/v0.2.140/RADAZ-Server-Setup-v0.2.140.exe) |

Həkim kompüterində Viewer quraşdırmaq kifayətdir. RADAZ Server klinikada ortaq arxiv saxlayan kompüter üçündür. Windows və planşet yenilənmələri ayrı yayımlanır. RADAZ ilkin sınaq mərhələsindədir (`preview`).

**Mövcud Windows quraşdırmasını yeniləmək üçün** RADAZ-da **Yardım → Yeniləmələri yoxla → Yenilə** seçin. Endirmə bitəndə işinizi saxlayıb **Proqramı yenidən aç** düyməsinə basın.

**Planşetdə** yenilənmə bildirişində **Yenilə** seçin və Android quraşdırıcısında təsdiqləyin. Yerli arxivi saxlamaq üçün mövcud tətbiqin üzərinə quraşdırın. Tətbiqi silmək və ya məlumatlarını təmizləmək həmin arxivi də silir.

## Animasiyalı yardım və planşetdə toxunma jestləri

- **Yardım** bölməsində **Animasiyalı istifadə qaydası** təlimatını açın. Windows-da **F10** düyməsindən də istifadə edə bilərsiniz. Azərbaycan, ingilis və rus dillərində 55 mövzu 7 bölmədə toplanıb. Funksiyanı adı ilə axtarın. **Windows** və ya **Planşet** seçdikdə həmin cihaz üçün addımlar görünür. **Fasilə** ilə animasiyanı dayandırın, **Təkrar** ilə yenidən izləyin.
- **Android planşetində** sümük yaşı panelində kiçik rentgenə toxunub böyüdün. **Atlasla müqayisə** pəncərəsində həm rentgeni, həm də etalonu iki barmaqla böyüdüb sürüşdürün. **WL / WW** rejimində bir barmağı şaquli sürüşdürərək parlaqlığı, üfüqi sürüşdürərək kontrastı dəyişin.
- **Android-də Atlasla müqayisə → İşarələr** bölməsində sümük və inkişaf mərhələsini seçin. **Yeni işarə çək** düyməsinə toxunub aktiv rentgendə sahəni işarələyin. **Nəticə → Düzəliş et** ilə yaşı ayla yazın və ya bir ay artırıb azaldın. Təsdiqlənmiş həkim rəyi modelin təxminindən ayrı göstərilir. İşarələr yalnız təlim nümunəsini ayrıca təsdiqlədikdə həmin planşetdə saxlanılır.
- **Çap önbaxışında** iki barmaqla vərəqi böyüdüb sürüşdürün. Çap olunacaq kadrı dəyişmək üçün **Tək** və ya **Hamısı** seçimini yoxlayın, sonra böyütmə və ya **WL / WW** aləti ilə bir barmağınızı sürüşdürün. **Stitch** pəncərəsində iki barmaqla ümumi görünüşü böyüdüb sürüşdürə bilərsiniz. Kadrların bir-birinə görə mövqeyi dəyişmir.

## Alətlər paneli, Aİ menyusu və ölçmələr

- Əsas alət panellərində çərçivəsiz ikonlar funksiyalarına görə yığcam qruplaşdırılıb. Firuzəyi xətt seçilmiş aləti göstərir.
- **Aİ** menyusundan **Yaşı təyin et**, **Aİ asistent**, **Anatomiya AI**, **Spine AI** və **Seqmentasiya AI** alətlərinə keçə bilərsiniz. Əlçatanlıq cihaza, seçilmiş görüntüyə və modul icazəsinə bağlıdır.
- **Android planşetində Viewer lisenziyası** üçün internetə qoşulun. **Yardım → Lisenziya açarını daxil et → Aktivləşdir** seçin. Açılan Android pəncərəsində Viewer açarını daxil edib **Aktivləşdir** düyməsinə toxunun. Əvvəl qeydiyyata alınmış planşetdə yenilənmə zamanı lisenziya avtomatik yoxlanır və əlavə cihaz yeri tutulmur.
- **Windows-da** bu cihazın özəl paketlərini **Yardım → Aİ modulları · Ödəniş və aktivasiya** bölməsində yoxlayın.
- **Android-də özəl Aİ modulları** üçün administrator müvafiq Android paketini klinika üçün yayımlayır və hər planşetə ayrıca müddətli icazə verir. Aktiv Viewer lisenziyası və internet bağlantısı lazımdır. RADAZ açılanda yalnız icazə verilmiş paketlər avtomatik endirilir. İcazəni yoxlamaq üçün **Aİ → Modullar və icazələr** bölməsini açın. Lazım olduqda **Yenilə** seçin.
- **Modullar və icazələr** pəncərəsi yoxlama davam edərkən də açılır. Endirmənin gedişini burada izləyin. Bağlantı kəsilsə, eyni icazə və paketlə endirmə son tam hissədən davam edə bilər. Hər modul ayrıca yoxlanıb hazır olduqda istifadəyə açılır.
- **Spine AI** yan proyeksiyada döş qəfəsi rentgenində T4–T12 kifoz bucağını yoxlamağa imkan verir. Bu paketə AP Cobb və bel lordozu modelləri daxil deyil. **Anatomiya AI** və **Seqmentasiya AI** uyğun aksial KT və MRT seriyasının seçilmiş hissəsində rəngli xəritə və konturlar göstərir. Hər modulun icazəsi ayrıdır.
- Bu üç model ümumi APK-ya daxil deyil. Hesablama kifayət qədər boş əməli yaddaşı olan 64 bitlik planşetdə aparılır. İcazə yoxlanarkən görüntü göndərilmir. Nəticələr yalnız tədqiqat üçündür. Klinik istifadə üçün təsdiqlənməyib.
- **RADAZ Voice** üçün alətlər panelindəki ayrıca mikrofon düyməsinə basın. Voice paketinin seçimi və aktivasiyası [radaz.space](https://radaz.space/voice/) üzərindən aparılır.
- Eyni görüntüdə çəkdiyiniz ölçülər rənglərinə görə fərqlənir. **Cobb** alətində hər xəttin ortasından ona perpendikulyar qırıq xətt çıxır. Bucağın qiyməti bu xətlərin kəsişməsində görünür. **Deviation** aləti miqyas məlum olduqda yerdəyişməni millimetrlə göstərir.
- Cobb xəttinin ucunu sürükləyərək bucağı dəyişin. Xətti bütöv hərəkət etdirmək üçün ortasından tutun. “Sil” menyusu sağ kliklə və ya planşetdə barmağı xəttin üzərində basılı saxladıqda açılır. Planşetdə xətti düzəltmək üçün əvvəlcə **Listələ** və ya **Zoom** rejiminə keçin.

## Sümük yaşı və Gaskin atlası

> **Yalnız qeyri-kommersiya tədqiqatı üçün.** Sümük yaşı modulu klinik istifadə üçün təsdiqlənməyib. Təxmini nəticəni həkim yoxlamalıdır.

### Windows və Android-də yaşı necə təyin etmək olar?

1. 18 yaşdan kiçik uşağın sol əlinin və biləyinin ağ-qara PA rentgenini açın. Dəstəklənən DICOM növləri `CR`, `DX` və `RG`-dir.
2. **Aİ → Yaşı təyin et** seçin. Aktiv kadrın sağ yuxarı küncündə panel açılır. Əl və bilək aydın seçiləndə RADAZ boş kənarları avtomatik kəsir. Barmaqların və biləyin tam göründüyünü yoxlayın. Lazım gəlsə, “Tam kadr” seçin. Orijinal DICOM faylı dəyişmir.
3. Cinsi yoxlayın. Doğum və müayinə tarixləri DICOM-dan oxunur. Çatışmayan tarixləri özünüz daxil edə bilərsiniz. Barmaqların və biləyin tam göründüyünü, görüntünün sol əlin PA rentgeni olduğunu təsdiqləyin.
4. Paneldə **Yaşı təyin et** düyməsini basın. Model sümük yaşını təxmin edir. Təqvim yaşı məlumdursa, panel iki yaş arasındakı fərqi ayla göstərir.

İlk istifadədə RADAZ [Ian Pan modelini](https://huggingface.co/ianpan/bone-age) avtomatik endirir və yoxlayır. Təxminən **337 MB** internet trafiki tələb olunur. Endirmə tamamlananadək pəncərəni açıq saxlayın. Model cihazda saxlandıqdan sonra hesablama internetsiz də işləyir. Modelin endirilməsi zamanı rentgen və pasiyent məlumatları göndərilmir.

### Windows və Android-də həkim yoxlaması

Əl rentgenində **nahiyə səhv qeyd edilə bilər**. Məsələn, DICOM-da `Body Part Examined` sahəsinə `CHEST` yazıla bilər. Xəbərdarlıq çıxanda həkim görüntünü yoxlayıb yalnız həmin kadr üçün təsdiq verə bilər. Tərəf, proyeksiya, format və yaş yoxlamaları qüvvədə qalır. Orijinal DICOM faylı dəyişmir.

Təsdiqdən sonra **Atlasla müqayisə** düyməsi ayrıca pəncərə açır. Rentgeni və etalonu yanaşı izləyin. **Sinxron** düyməsi ilə hər iki görüntünü birlikdə böyüdə və sürüşdürə bilərsiniz. Gaskin atlasında oğlanlar üçün 31, qızlar üçün 27 etalon var. Hər etalonun işarəli və işarəsiz görüntüsü, həmçinin Azərbaycan dilində izahı var. Cəmi **58 etalon və 116 görüntü** təqdim olunur.

**B** paneli seçilmiş cinsə və ilk sümük yaşı təxmininə uyğun ən yaxın etalonu açır. Məsələn, 23 aylıq təxmində 24 aylıq etalon görünür. **C · 18 ay** düyməsi ilə qonşu etalona keçə bilərsiniz. Həkimin yazdığı yaş saxlanılır.

**Etalon** bölməsində izahları oxuyun. **Nəticə** bölməsində təxminlə razısınızsa **Uyğundur** seçin. Dəyişmək üçün **Seçilmiş etalonun yaşını götür** düyməsindən istifadə edin və ya yekun yaşı özünüz ayla yazın.

Təlim üçün nümunə saxlamaq istəsəniz, **Təsdiqlə və təlimə göndər** düyməsini basın. Görüntünün aydın olduğunu, üzərində şəxsi məlumat olmadığını və onu təlimdə istifadə etməyə icazəniz olduğunu təsdiqləyin. **Təlimə göndər** düyməsi seçilmiş görüntünü və yekun yaşı yalnız həmin cihazın yerli təlim bazasına yazır. Model avtomatik yenidən öyrədilmir. Atlasın etalonları təlim bazasına əlavə edilmir.

Planşetdə nahiyə xəbərdarlığı çıxarsa, modelin avtomatik endirilməsi həkim təsdiqindən sonra başlayır. **Yardım → Sümük yaşı · Ekspert pilotu** dəvətli həkimlər üçün ayrıca tədqiqat portalını açır.

*Atlas mənbəyi* — C. M. Gaskin, S. L. Kahn, J. C. Bertozzi və P. M. Bunch. *Skeletal Development of the Hand and Wrist. A Radiographic Atlas and Digital Bone Age Companion.* Oxford University Press, 2011.

## Gündəlik istifadə

- Viewer-də **görüntüləmə və ölçmə** üçün parlaqlıq və kontrastı (WW/WL) tənzimləyin, görüntünü böyüdün, panelləri sinxronlaşdırın. Məsafə, bucaq, Cobb bucağı, elliptik ROI, ox və şərh alətlərindən istifadə edin. Rentgen kadrlarını birləşdirib kəsə və birləşmiş görüntüdə ölçmə apara bilərsiniz.
- **MPR və 3D** bölmələrində KT və MRT seriyalarına müxtəlif müstəvilərdə baxın. Sümük, damar, ağciyər, hava yolları, MIP və MinIP görünüşlərini seçin. Smart Volume əlavə tədqiqat modulunda başqa seriyaya keçib geri qayıdanda konturlar, böyütmə və görüntünün mövqeyi saxlanılır.
- DICOM faylını, qovluğu və ya ZIP, RAR, 7z arxivini açın. Windows-da CD/DVD-dən götürülən görüntülər **Local arxiv** bölməsində qalır. **PACS** bölməsində müayinə axtarıb C-GET və ya C-MOVE ilə endirə bilərsiniz. Windows qəbuledicisi C-STORE dəstəkləyir.
- **DICOM Network → RADAZ İnternet** bölməsində cihaz adı və RADAZ ID ilə dəvət göndərin. Qarşı tərəf dəvəti qəbul etdikdən sonra hər iki cihaz bir-birinə müayinə göndərə bilər. Göndərərkən alıcının konkret cihazını seçin.
- Windows-da **RADAZ Voice** ilə diktə edin, mətni yoxlayın və hesabatı Word və ya PDF kimi saxlayın. JPEG, PNG, BMP, DICOM və video ixracı, adi printer, PDF və DICOM film çapı dəstəklənir.

### Anatomiya AI və RADAZ Voice

**Anatomiya AI** Windows-da KT və MRT seriyasına uyğun modeli seçir. Lazım olan modellər ilk istifadədə endirilir və hesablama həmin kompüterdə aparılır. Viewer və MPR-də rəngli xəritəni açın, Azərbaycan və ya latın dilində adları seçin. Məsələn, axtarışa “Mədə” yazıb **Enter** basın. Beyin strukturları, qaraciyər seqmentləri, fəqərələr, əzələlər, damarlar və bronxlar üçün işarələr mövcuddur. Rentgen və ultrasəs üçün anatomiya modeli yoxdur. Anatomiya AI klinik istifadə üçün təsdiqlənməyib. Nəticələri həkim yoxlamalıdır.

**RADAZ Voice** mikrofon və pauza düymələri olan yığcam panel açır. Windows-da Viewer-i kiçiltdikdə RADAZ Voice mikrofonu gizlənir, bərpa etdikdə yenidən görünür. Viewer-i bağladıqda mikrofon da bağlanır. Tamamlanmamış diktə varsa, **Davam et** seçərək işinizə qayıda bilərsiniz. Paneli görüntünün üzərində siçanla, planşetdə barmaqla daşımaq olar. Windows-da diktədən sonra hesabatı yoxlayıb öz Gmail hesabınızdan göndərə bilərsiniz. Əvvəlki alıcılar ünvan sahəsində görünür. Hesab bağlantısını həkim kabinetində **Telefon və planşet** bölməsindən bağlamaq olar.

### Çap, disk və e-poçt

- **Çap önbaxışı → Bölgü** ilə 1×1-dən 6×6-ya qədər düzülüş seçin. “Çap üçün seçilmiş görüntülər” pəncərəsində kadrları sürükləyin və ya ox düymələri ilə sıralayın. Önbaxış, PDF və DICOM çapı bu ardıcıllığı saxlayır. Hər pasiyent ayrıca səhifədə çap olunur və məlumatları səhifənin yuxarısında bir dəfə göstərilir.
- **E-poçtdan idxal** Gmail və Mail.ru məktublarındakı DICOM, ZIP, RAR və 7z əlavələrini yerli arxivə gətirir. İdxalı arxa planda davam etdirmək və yarımçıq faylları yenidən sınamaq olar. Məktubun mətnindəki paylaşım keçidləri avtomatik açılmır.
- Windows-da **CD/DVD** bölməsində ZIP hazırlayıb **E-poçtla göndər** seçin. 15 MB-dək DICOM paketi DICOMDIR ilə birlikdə Gmail əlavəsi kimi göndərilir. Daha böyük tam ZIP üçün Google Drive-da yalnız alıcıya baxış icazəsi verin və ya əvvəlcədən paylaşdığınız faylın keçidini əlavə edin. Avtomatik yükləmə ilk dəfə Drive API üçün Google Desktop tətbiqinin JSON faylını və hesab icazəsini tələb edir.
- Oflayn görüntüləyici CD/DVD, ISO və tam ZIP paketində qalır. Paylaşmadan əvvəl seçilmiş müayinələri, alıcının ünvanını və paylaşma icazəsini yoxlayın.

## RADAZ Server

Klinika bir neçə iş yerindən eyni arxivə baxmaq üçün [RADAZ Server quraşdırıcısını](https://github.com/drnaghiyev/RADAZ-D-COM/releases/download/v0.2.140/RADAZ-Server-Setup-v0.2.140.exe) ayrıca endirə bilər. Serveri radaz.space aktivasiya kodu ilə işə salın. Quraşdırma zamanı ehtiyat nüsxə qovluğunu seçmək məcburi deyil.

Həkim kompüterində **PACS** ayarlarını açın. Qoşulma kodunu və ya serverin IP ünvanını, portunu və AE Title dəyərini daxil edin. Müayinəni serverdən birbaşa açanda Viewer onu kompüterin yerli arxivinə köçürmür.

Administrator səhifəsində **Yenilə** düyməsi yeni paketin rəqəmsal imzasını yoxlayır. Yeni versiya işə düşməsə, server əvvəlki versiyaya qayıdır.

## Buraxılış tarixçəsi

Hər versiya nömrəsi həmin buraxılışın tam qeydlərini açır. 0.2.4–0.2.97 aralığındakı dəyişikliklər üçün cədvəlin sonundakı **Əvvəlki buraxılışlar** bölməsini açın. Bütün paketlər [GitHub Releases](https://github.com/drnaghiyev/RADAZ-D-COM/releases) bölməsindədir.

| Buraxılış | Nə dəyişdi? |
| --- | --- |
| [0.2.140](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.140) | Windows və Android 0.2.140-tablet.1 əl-bilək sahəsini avtomatik seçir. Atlas ilk təxminə ən yaxın etalonu açır. Cobb xəttini sol düymə ilə yavaş sürüklədikdə “Sil” menyusu açılmır. Planşetdə uzun basma saxlanılıb. Windows-da mikrofon Viewer ilə birlikdə gizlənir və bağlanır. |
| [0.2.138](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.138) | Android 0.2.138-tablet.4 versiyasında Aİ paketlərinin endirmə gedişi görünür və kəsilən endirmə davam edir. Atlasda əl ilə inkişaf işarələri və aylıq yaş düzəlişləri əlavə edildi. Android 0.2.138-tablet.3 versiyasında Spine AI (döş kifozu), Anatomiya AI və Seqmentasiya AI tədqiqat paketləri administratorun icazəsi ilə avtomatik endirilir. Android 0.2.138-tablet.2 versiyasında Yardım menyusundan Viewer lisenziyasının aktivləşdirilməsi düzəldildi. Yardıma 55 mövzu üzrə animasiyalı təlimat əlavə edildi. Planşetdə sümük yaşı, Atlas, çap önbaxışı və Stitch üçün toxunma jestləri genişləndirildi. Əsas alət panelləri yığcamlaşdırıldı. Çərçivəsiz ikonlar qruplaşdırıldı, seçilmiş alət firuzəyi xətlə göstərilir. Windows və Android 0.2.138-tablet.1 üçün Aİ menyusu və hər cihaz üzrə özəl paketlərin aktivasiya bölməsi əlavə edildi. RADAZ Voice ayrıca mikrofon düyməsindən açılır. Ölçülər fərqli rənglərdə göstərilir. Cobb bucağı qırıq xətlərin kəsişməsində, Deviation isə miqyas məlum olduqda millimetrlə göstərilir. |
| [0.2.137](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.137) | Əvvəlki Windows versiyaları yenilənməni tanısın deyə imzalı fayl siyahısının ölçüsü azaldıldı. Gaskin atlası tam saxlanıldı. Android 0.2.137-tablet.1-də modelin avtomatik endirilməsi düzəldildi. Həkim təsdiqi, sağ yuxarı panel, Atlasla müqayisə, yaş düzəlişi və yerli təlim bazası əlavə edildi. |
| [0.2.136](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.136) | Windows-da əl-bilək işarəsi, sağ yuxarı panel, ayrıca Atlas pəncərəsi, yekun yaşın düzəldilməsi və yerli təlim nümunələri əlavə edildi. |
| [0.2.135](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.135) | Əl rentgenində DICOM nahiyəsi səhv olduqda həkim seçilmiş kadrı təsdiqləyib davam edə bilir. |
| [0.2.134](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.134) | Sümük yaşı modeli Windows-da ilk istifadədə avtomatik endirilir, yoxlanılır və oflayn istifadə üçün saxlanılır. |
| [0.2.133 sınaq](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.133-bone-preview) · [0.2.132 sınaq](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.132-bone-preview) | Sümük yaşının yerli hesablanması və modelin avtomatik endirilməsi ayrıca Windows ZIP paketlərində sınaqdan keçirildi. Bu iki sınaq avtomatik yenilənmə kanalına daxil edilmədi. |
| [0.2.131](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.131) | Çap bölgüsü və görüntülərin sıralanması yeniləndi. Planşetin sonrakı düzəlişlərinə ekspert pilotu, yerli sümük yaşı hesablaması və modelin avtomatik endirilməsi daxil oldu. |
| [0.2.130](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.130) | Windows-da disk yazma paneli ekranın mərkəzinə keçirildi. DICOM paketlərini Gmail və Google Drive vasitəsilə paylaşmaq mümkün oldu. |
| [0.2.129](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.129) · [0.2.128](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.128) | Voice panelinin ölçüsü tənzimləndi. Planşetdə mikrofonun yenidən başladılması və panelin barmaqla daşınması təkmilləşdirildi. Windows-da panelin bağlanma xətası və DICOM adlarında Azərbaycan və kiril hərflərinin göstərilməsi düzəldildi. Anatomiya modellərinin seçimi və yüklənməsi avtomatlaşdırıldı. |
| [0.2.127](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.127) | Həkimin Gmail hesabından hesabat göndərişi, yadda saxlanan alıcılar və KT/MRT üçün axtarışlı Anatomiya AI xəritəsi əlavə edildi. |
| [0.2.126](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.126) | Windows buraxılışlarına ayrıca RADAZ Server quraşdırıcısı, administrator panelindən imzalı yenilənmə və əvvəlki versiyaya avtomatik qayıdış əlavə olundu. |
| [0.2.125](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.125) | Arxivdə seriyalara ayrıca baxmaq, seçilənləri diskə yazmaq və ya silmək olur. Disk yazıdan sonra avtomatik çıxır, yeni disk tanınır. Saxlanmış 3D video yeni seriya kimi açılır. PACS-dən RADAZ Server-ə qoşulmaq olur. Son pəncərə bağlandıqda Viewer çıxır, qəbul xidməti işləyir. |
| [0.2.124](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.124) · [0.2.125](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.125) | Şəkil, seriya və video ixracından sonra aktiv kəsik və görüntü ayarları saxlanılır. Arxivdə və ya PACS-də pasiyentə iki dəfə klikləmək Viewer-i yenidən açır. |
| [0.2.123](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.123) · [0.2.122](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.122) | DICOM-da göstərilibsə, aktiv kəsiyin qalınlığı sağ aşağı küncdə millimetrlə görünür. Çapda pasiyentlər ayrı səhifələrə bölünür və hər səhifədə bir başlıq qalır. |
| [0.2.121](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.121) · [0.2.117](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.117) · [0.2.116](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.116) · [0.2.115](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.115) | DICOM Network-də RADAZ ID ilə qarşılıqlı dəvət, konkret cihazın seçimi və böyük seriyaların paralel ötürülməsi əlavə edildi. İcazələr, DICOM kalibrasiyası, ixrac qovluğu və Windows qısayolunun bərpası düzəldildi. |
| [0.2.114](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.114) · [0.2.113](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.113) · [0.2.111](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.111) | Smart Volume-da konturlar və baxış mövqeyi saxlanılır. Arxa planda PACS yükləməsi aktiv pasiyenti dəyişmir. Gmail və Mail.ru əlavələrinin idxalı və 7z arxivlərinin açılması əlavə edildi. |
| [0.2.110](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.110) · [0.2.108](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.108) · [0.2.103](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.103) · [0.2.98](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.98) | Alətləri sürükləyib sıralamaq, iki barmaqla böyütmək və bir neçə müayinəni eyni diskə yazmaq mümkün oldu. Hava yollarının 3D görünüşü, planşetin yaddaşına uyğun keyfiyyət seçimi, 2D-yə qayıdış və yarımçıq ötürmələrin davamı təkmilləşdirildi. |

<details>
<summary>Əvvəlki buraxılışlar · 0.2.4–0.2.97</summary>

| Buraxılış | Əsas dəyişikliklər |
| --- | --- |
| [0.2.97](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.97) | Windows və Android-də ölçüləri sürükləmək asanlaşdı. Planşetdə MPR xətlərinin toxunma sahəsi genişləndi, 3D yaddaşa uyğunlaşdırıldı və proqramdaxili yeniləmə yoxlaması əlavə edildi. |
| [0.2.94](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.94) · [0.2.93](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.93) · [0.2.92](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.92) · [0.2.91](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.91) · [0.2.90](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.90) | DICOM Network vasitəsilə radioloqa, növbətçiyə və ikinci rəy üçün göndərişlər əlavə edildi. Klinikanın əməkdaşları, icazələri, növbə cədvəli, avtomatik göndərişləri və bağlantıları üçün ayarlar yaradıldı. |
| [0.2.87](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.87) · [0.2.85](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.85) | Diskə yazılan müayinələrin seçimi dəqiqləşdirildi. Rentgen kadrlarını ayrıca pəncərədə birləşdirmək, kəsmək, ölçmək və birləşmiş görüntünü DICOM kimi saxlamaq mümkün oldu. |
| [0.2.75](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.75) · [0.2.74](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.74) · [0.2.73](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.73) · [0.2.72](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.72) | Diskdəki Lite görüntüləyici JPEG önbaxışlarından istifadə etməyə başladı. Təkrar C-STORE qəbulu, seriya miniatürləri, rentgen ölçülərinin çapı və ayrıca DICOM nüsxəsi, ultrasəs videosunun idarəsi yeniləndi. |
| [0.2.64](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.64) · [0.2.63](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.63) · [0.2.61](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.61) | Yeri dəyişdirilmiş menyuların bərpası, sensor ekranda hərəkət və ölçmə, qovluq və arxivlərin birbaşa seçimi təkmilləşdirildi. |
| [0.2.50](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.50) · [0.2.49](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.49) | AI köməkçisində yarımçıq cavabların hesabata düşməsinin qarşısı alındı. Smart Volume-a fırça, pozan, bir neçə kontur, interpolyasiya, həcm ölçümü, 3D səth və əlavə MedSAM2 tədqiqat modulu daxil edildi. |
| [0.2.48](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.48) · [0.2.47](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.47) · [0.2.46](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.46) | Windows paketi kiçildildi. Viewer, MPR və 3D-də qrafik yaddaşdan istifadə azaldıldı. Bölünmüş panellərə seriya daşıyarkən yaranan qara ekran problemi düzəldildi. |
| [0.2.45](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.45) · [0.2.44](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.44) · [0.2.43](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.43) · [0.2.42](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.42) · [0.2.41](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.41) | İdxalın ümumi faizi, mənbə və fayl sayı bir yerdə göstərildi. Alət qruplarını adlandırmaq və saxlamaq, kəsikləri fasiləsiz dəyişmək, panelləri anatomik mövqeyə görə sinxronlaşdırmaq mümkün oldu. |
| [0.2.40](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.40) · [0.2.39](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.39) · [0.2.38](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.38) · [0.2.37](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.37) | Uğursuz yeniləmədən sonra əvvəlki versiyaya qayıdış təkmilləşdirildi. Arxiv və PACS-dən RADAZBRIDGE-ə göndəriş, ünvan və AE ayarları, saytdan alınan lisenziya açarlarının aktivləşdirilməsi əlavə edildi. |
| [0.2.36](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.36) · [0.2.35](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.35) · [0.2.34](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.34) · [0.2.33](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.33) · [0.2.32](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.32) · [0.2.31](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.31) · [0.2.30](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.30) | Alət panelinin ölçüsü və düzülüşü ekrana uyğunlaşdırıldı. Qrupları sürükləyib sıralamaq, dar ekranda əlavə əmrləri menyudan açmaq mümkün oldu. |
| [0.2.29](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.29) · [0.2.28](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.28) | RADAZ ayrıca Windows pəncərəsində açılmağa başladı. Oflayn quraşdırıcıya Node.js, Python və FFmpeg daxil edildi. Qısayollar yerli xidmətləri avtomatik başladır. |
| [0.2.27](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.27) · [0.2.26](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.26) | Ayaq tağı ölçüsünü və elliptik ROI-ni daşımaq, tutacaqlardan redaktə etmək mümkün oldu. **Sıfırla** görünüşü bərpa edir, cari kəsik və ölçülər saxlanılır. |
| [0.2.25](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.25) · [0.2.24](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.24) · [0.2.23](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.23) · [0.2.22](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.22) | Yeniləməni təkrar sınamaq və proqramı yenidən başlatmaqla bağlı xətalar düzəldildi. WW/WL KT və MRT-də seçilmiş seriya üzrə sinxronlaşdırıldı, rentgendə aktiv görüntüyə tətbiq edildi. |
| [0.2.21](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.21) · [0.2.20](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.20) · [0.2.19](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.19) | CD/DVD-dən köçürmə zamanı hazır görüntülər dərhal açılmağa başladı. 0.2.21-dən onlar daimi yerli arxivdə qalır. Arxivdən və PACS-dən iki kliklə Viewer-ə qayıdış əlavə olundu. |
| [0.2.18](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.18) · [0.2.17](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.17) · [0.2.16](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.16) · [0.2.15](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.15) | Loqo, başlıq, lisenziya və modul qiymətlərinin görünüşü yeniləndi. Diskdən oxuma, ox və qələm redaktəsi, çap önbaxışında **Tək / Hamısı** seçimi və MPR-in tam ekran rejimi təkmilləşdirildi. |
| [0.2.14](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.14) · [0.2.13](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.13) · [0.2.12](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.12) · [0.2.11](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.11) · [0.2.10](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.10) · [0.2.9](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.9) | CD/DVD idxalı, ölçmələr, siçanla idarəetmə, ayrıca MPR və 3D pəncərələri, kəsiklərin koordinatları, lokalizator və avtomatik yeniləmə bildirişləri yeniləndi. |
| [0.2.7](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.7) · [0.2.6](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.6) · [0.2.5](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.5) · [0.2.4](https://github.com/drnaghiyev/RADAZ-D-COM/releases/tag/v0.2.4) | Kiçik ekranlarda düymələr, arxiv və PACS cədvəlləri, Yardım menyusu, CR cihazlarından qəbul, yerli serverin və yeniləyicinin işə düşməsi düzəldildi. |

</details>

## Quraşdırma və dəstək

- Windows-da endirdiyiniz `RADAZ-Setup-v0.2.140.exe` faylını açın. Tələb olunan komponentlər paketə daxildir. Proqramı iş masasındakı **RADAZ** qısayolundan başladın.
- Android-də `RADAZ-Tablet-0.2.140-1.apk` faylını açın. İlk dəfə **Quraşdır**, mövcud tətbiq üçün **Yenilə** seçin. Planşetdə Android System WebView yenilənmiş olmalıdır.
- GitHub-da quraşdırıcılar müvafiq buraxılışın **Assets** bölməsindədir. **Source code (zip)** və **Source code (tar.gz)** arxivlərində quraşdırıcı yoxdur.
- Windows-da əsas Viewer-in standart demo müddəti altı təqvim ayıdır. Qalan müddəti **Yardım → Lisenziya** bölməsində yoxlayın.
- Problem bildirərkən RADAZ versiyasını, əməliyyat sistemini və xəta mətnini yazın. Açıq GitHub səhifəsinə pasiyentin DICOM fayllarını, şəxsi məlumatlarını və ya onları göstərən ekran şəkillərini yerləşdirməyin.

**English** · [Windows installer](https://radaz.space/download) · [Android tablet APK](https://radaz.space/download/android) · [Release history](https://github.com/drnaghiyev/RADAZ-D-COM/releases)

This public repository distributes RADAZ installers and signed updates. The application source is maintained separately in a private repository. Use the release assets to install RADAZ. Existing update URLs and published package hashes are preserved.
