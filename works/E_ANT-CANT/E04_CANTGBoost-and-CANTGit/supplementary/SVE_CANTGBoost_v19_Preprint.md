---
title: "SVE Engine / CANTGBoost v19.0.0"
subtitle: "Evidence-Gated Phase Geometry, Extreme-Survival Control, Provenance-Aware Co-Discovery, and an Open Prior-Art Registry"
author:
  - "Artiom Kovnatsky — Independent Researcher"
date: "2 August 2026"
lang: en
toc: true
toc-depth: 3
numbersections: false
link-citations: true
papersize: a4
geometry: margin=25mm
fontsize: 10.5pt
header-includes:
  - |
    ```{=latex}
    \usepackage{fontspec}
    \usepackage{xeCJK}
    \usepackage{ucharclasses}
    \usepackage{bidi}
    \usepackage{microtype}
    \usepackage{booktabs,longtable,array,tabularx}
    \usepackage{enumitem}
    \usepackage{xcolor}
    \usepackage{tikz}
    \usetikzlibrary{arrows.meta,positioning,shapes.geometric,fit,calc}
    \usepackage{fancyhdr}
    \usepackage{lastpage}
    \setmainfont{DejaVu Serif}
    \setsansfont{DejaVu Sans}
    \setmonofont{DejaVu Sans Mono}
    \setCJKmainfont{Noto Serif CJK SC}
    \newfontfamily\hebrewfont{Noto Serif Hebrew}
    \newfontfamily\arabicfont[Script=Arabic]{Noto Naskh Arabic}
    \newfontfamily\cjkfont{Noto Serif CJK SC}
    \setTransitionsForHebrew{\hebrewfont}{\normalfont}
    \setTransitionsForArabic{\arabicfont}{\normalfont}
    \setTransitionsForCJK{\cjkfont}{\normalfont}
    \definecolor{sveblue}{HTML}{174A7E}
    \definecolor{svegray}{HTML}{4F5963}
    \definecolor{svelight}{HTML}{EEF4F8}
    \hypersetup{colorlinks=true,linkcolor=sveblue,citecolor=sveblue,urlcolor=sveblue,pdftitle={SVE Engine / CANTGBoost v19.0.0 Architecture Release},pdfauthor={Artiom Kovnatsky}}
    \pagestyle{fancy}
    \fancyhf{}
    \fancyhead[L]{\small SVE Engine / CANTGBoost v19.0.0}
    \fancyhead[R]{\small Architecture Release and Prior Art}
    \fancyfoot[C]{\small \thepage\ / \pageref{LastPage}}
    \setlength{\headheight}{14pt}
    \setlist{nosep,leftmargin=*}
    \renewcommand{\arraystretch}{1.15}
    ```
---

> **Dedication.** Dedicated to all humanity: to those who create, test, correct, preserve, and share knowledge.
>
> **Prior-art and licensing notice.** This manuscript is prepared for public prior-art registration on Zenodo under the SVE Meta-License v4.0 framework. The current repository-level license is described precisely in Section 7; the proposed GPLv3-or-later plus CC BY-NC-SA 4.0 dual-layer structure is a legal-design proposal, not a claim that the repository already contains the complete text of both licenses.
>
> **Version.** 19.0.0 Architecture Release. DOI: *to be assigned by Zenodo*.

# Multi-Lingual Abstracts

## 1. English

This architecture-release preprint records the prior art, mathematical design, implemented mechanisms, controlled experiments, negative results, and open hypotheses of the SVE Engine / CANTGBoost lineage through version 19.0.0. The system is organized around an evidence-gated chain from ontology and functional representation to local operator geometry, uncertainty estimation, selective prediction, survival-state control, provenance, and co-discovery. Its v19 additions include complex phase embeddings, FFT-based holographic bind/unbind, statistically learned RotatE-style relation phases, a Kuramoto order parameter for measurable resonance, a four-state ShipMode finite-state machine with a separate rollback action, a per-instance 99.99% BUNKER whitelist, Canon and Boldness ledgers, exact small-coalition Shapley attribution, hash-chained guestbook provenance, and a co-discovery DAG with two-tier anti-Sybil defense. The final preserved release evidence reports 309/309 source tests and 309/309 clean-wheel tests. Controlled experiments show large effects for BUNKER poisoning suppression, restricted-mode uncertainty inflation, rollback recovery, synthetic contradiction detection, phantom-royalty elimination, and anti-Sybil protection. Independent memory measurements report approximately 46% to 68.5% lower peak RSS for the v18/v19 path, while three v19 wall-clock repetitions remained within the declared 15% overhead budget. The paper explicitly rejects literal Higgs-field and gematria interpretations, preserves failed calibration and noisy timing results, and treats real-LLM grounding, semantic vorticity, hydrodynamics, moduli-space phase classes, weight rollback, privacy, and Byzantine consensus as falsifiable backlog rather than accomplished results.

## 2. Русский

Этот препринт архитектурного релиза фиксирует prior art, математический замысел, реализованные механизмы, контролируемые эксперименты, отрицательные результаты и открытые гипотезы SVE Engine / CANTGBoost вплоть до версии 19.0.0. Система строится как evidence-gated цепочка: онтология и функциональное представление переходят в локальную операторную геометрию, оценку неопределённости, selective prediction, управление режимами выживания, provenance и совместное открытие. В v19 добавлены комплексные фазовые эмбеддинги, FFT-связывание и развязывание HRR, статистически выученные RotatE-фазы отношений, параметр порядка Курамото для измеримого резонанса, четырёхсостоянийный автомат ShipMode с отдельным действием rollback, построчный whitelist BUNKER 99,99%, регистры Canon и Boldness, точная Shapley-атрибуция для малых коалиций, хеш-связанный журнал вкладов и DAG совместных открытий с двухуровневой anti-Sybil защитой. Финальные сохранённые логи показывают 309/309 тестов исходников и 309/309 тестов установленного wheel. Контролируемые эксперименты дают крупные эффекты для подавления poisoning в BUNKER, увеличения неопределённости в RESTRICTED, восстановления после rollback, synthetic contradiction detection, устранения phantom royalties и защиты от Sybil-атак. Независимые измерения памяти показывают снижение peak RSS примерно на 46–68,5%, а три повтора v19 остаются внутри бюджета overhead 15%. Буквальные модели поля Хиггса и гематрии отвергаются; реальные LLM, вихревые индексы, гидродинамика, moduli space, rollback весов, privacy и Byzantine consensus остаются открытым backlog.

## 3. Deutsch

Dieses Preprint zum Architektur-Release dokumentiert den Prior Art, die mathematische Konstruktion, implementierte Mechanismen, kontrollierte Experimente, negative Ergebnisse und offene Hypothesen der SVE-Engine/CANTGBoost-Linie bis Version 19.0.0. Die Architektur folgt einer evidenzgebundenen Kette von Ontologien und funktionalen Repräsentationen über lokale Operatorgeometrie, Unsicherheitsschätzung und selektive Vorhersage bis zu Überlebenszuständen, Provenienz und Co-Discovery. Version 19 ergänzt komplexe Phasen-Embeddings, FFT-basiertes HRR-Binden und -Entbinden, statistisch gelernte RotatE-Relationsphasen, einen Kuramoto-Ordnungsparameter, einen vierzuständigen ShipMode-Automaten mit separater Rollback-Aktion, eine instanzweise 99,99%-BUNKER-Whitelist, Canon- und Boldness-Ledger, exakte Shapley-Zurechnung für kleine Koalitionen, eine hashverkettete Guestbook-Provenienz und einen Co-Discovery-DAG mit zweistufiger Anti-Sybil-Abwehr. Die final erhaltenen Release-Protokolle weisen 309/309 bestandene Source-Tests und 309/309 bestandene Wheel-Tests aus. Kontrollierte Versuche zeigen große Effekte bei der Unterdrückung vergifteter Eingaben im BUNKER-Modus, bei der Unsicherheitsinflation im RESTRICTED-Modus, bei Rollback-Recovery, synthetischer Widerspruchserkennung, der Eliminierung phantomartiger Vergütungen und der Sybil-Abwehr. Unabhängige Speicherläufe ergeben etwa 46–68,5% geringeren Peak-RSS; drei v19-Zeitmessungen blieben innerhalb des 15%-Overhead-Budgets. Nicht belegte Higgs-, Gematrie- und Quantenmetaphern werden verworfen; reale LLM-Grounding-Tests, semantische Vortizität, Hydrodynamik, Moduli-Räume, Weight-Rollback, Privacy und byzantinische Sicherheit bleiben offene Hypothesen.

## 4. Суржик

Цей architecture-release препринт фіксує prior art, математичну конструкцію, реалізовані механізми, контрольовані експерименти, негативні результати та відкриті гіпотези SVE Engine / CANTGBoost до версії 19.0.0. Система побудована як evidence-gated ланцюг: онтологія і функціональне представлення переходять у локальну геометрію операторів, оцінку uncertainty, selective prediction, режими виживання, provenance і co-discovery. У v19 є комплексні фазові embeddings, FFT HRR bind/unbind, статистично вивчені RotatE-фази відношень, Kuramoto order parameter, чотири постійні ShipMode стани плюс окрема rollback-дія, построчний 99,99% BUNKER whitelist, Canon і Boldness ledgers, exact Shapley для малих груп, hash-chained guestbook і co-discovery DAG з двома anti-Sybil рівнями. Фінальні логи показують 309/309 source tests і 309/309 wheel tests. Контрольовані абляції дають сильні ефекти для poisoning suppression, uncertainty inflation, rollback recovery, synthetic contradictions, phantom-royalty removal і Sybil defense. Незалежні memory runs показали приблизно 46–68,5% менший peak RSS; три wall-clock повтори лишилися в budget ≤15%. Literal Higgs field, gematria phase та інші красиві, але неперевірені метафори не приймаються як механізми. Реальні LLM, семантичні вихрі, hydrodynamics, moduli space, rollback ваг, privacy і Byzantine consensus залишаються backlog, який треба окремо фальсифікувати.

## 5. Українська

Цей препринт архітектурного релізу фіксує пріоритетні розробки, математичну конструкцію, реалізовані механізми, контрольовані експерименти, негативні результати та відкриті гіпотези лінії SVE Engine / CANTGBoost до версії 19.0.0. Архітектура організована як ланцюг, керований доказами: від онтологій і функціональних представлень через локальну геометрію операторів, оцінювання невизначеності та вибіркове прогнозування до режимів виживання, походження даних і спільного відкриття. Версія 19 додає комплексні фазові вбудовування, FFT-зв’язування і розв’язування HRR, статистично вивчені фази відношень RotatE, параметр порядку Курамото, автомат ShipMode з чотирма сталими станами та окремою дією відкату, построчний 99,99% список дозволу BUNKER, журнали Canon і Boldness, точну атрибуцію Шеплі для малих коаліцій, хеш-зв’язаний журнал внесків та DAG спільних відкриттів із дворівневим захистом від Sybil-атак. Фінальні журнали релізу засвідчують 309/309 тестів вихідного коду і 309/309 тестів wheel. Контрольовані експерименти показують великі ефекти для придушення poisoning, інфляції невизначеності, rollback-відновлення, синтетичного виявлення суперечностей, усунення phantom royalties та anti-Sybil захисту. Незалежні вимірювання дають близько 46–68,5% зменшення peak RSS; три часові повтори залишилися в межах бюджету overhead 15%. Непідтверджені метафори відкидаються, а реальні LLM, семантична вихровість, гідродинаміка, moduli space, відкат ваг, privacy і Byzantine consensus залишаються відкритими перевірюваними гіпотезами.

## 6. Hebrew

::: {dir="rtl"}
מאמר קדם-פרסום זה של גרסת הארכיטקטורה מתעד ידע מוקדם, מבנה מתמטי, מנגנונים ממומשים, ניסויים מבוקרים, תוצאות שליליות והשערות פתוחות של SVE Engine / CANTGBoost עד גרסה 19.0.0. הארכיטקטורה בנויה כשרשרת הנשלטת בראיות: מאונטולוגיות ומייצוגים פונקציונליים אל גאומטריה מקומית של אופרטורים, הערכת אי-ודאות, חיזוי סלקטיבי, מצבי הישרדות, מקוריות נתונים וגילוי משותף. גרסה 19 מוסיפה הטמעות פאזה מרוכבות, קישור ופירוק HRR באמצעות FFT, פאזות יחסים בסגנון RotatE הנלמדות סטטיסטית, פרמטר סדר של קורמוטו, מכונת מצבים ShipMode עם ארבעה מצבים מתמידים ופעולת rollback נפרדת, רשימת היתר BUNKER של 99.99% לכל דוגמה, יומני Canon ו-Boldness, שיוך Shapley מדויק לקואליציות קטנות, יומן מקוריות משורשר-גיבוב, ו-DAG של גילוי משותף עם הגנת anti-Sybil דו-שכבתית. יומני השחרור הסופיים מדווחים על 309 מתוך 309 בדיקות מקור ו-309 מתוך 309 בדיקות wheel. ניסויים מבוקרים מצביעים על אפקטים גדולים בדיכוי poisoning, בהגדלת אי-הוודאות במצב מוגבל, בהתאוששות rollback, בזיהוי סתירות סינתטיות, בביטול תמלוגים מדומים ובהגנת Sybil. מדידות זיכרון עצמאיות מצאו ירידה של כ-46% עד 68.5% בשיא RSS; שלוש חזרות זמן נשארו בתוך תקציב overhead של 15%. פרשנויות מילוליות של שדה היגס וגימטריה נדחות, ואילו grounding של LLM אמיתי, מערבולות סמנטיות, הידרודינמיקה, מרחבי מודולים, rollback של משקלים, פרטיות וקונצנזוס ביזנטי נשארים כהשערות פתוחות.
:::

## 7. Ελληνικά

Η παρούσα προδημοσίευση έκδοσης αρχιτεκτονικής καταγράφει την προγενέστερη τεχνική, τη μαθηματική σχεδίαση, τους υλοποιημένους μηχανισμούς, τα ελεγχόμενα πειράματα, τα αρνητικά αποτελέσματα και τις ανοικτές υποθέσεις της γενεαλογίας SVE Engine / CANTGBoost έως την έκδοση 19.0.0. Η αρχιτεκτονική ακολουθεί μία αλυσίδα ελεγχόμενη από τεκμήρια: από οντολογίες και συναρτησιακές αναπαραστάσεις προς τοπική γεωμετρία τελεστών, εκτίμηση αβεβαιότητας, επιλεκτική πρόβλεψη, καταστάσεις επιβίωσης, προέλευση δεδομένων και συν-ανακάλυψη. Η v19 προσθέτει μιγαδικές ενσωματώσεις φάσης, HRR δέσμευση/αποδέσμευση μέσω FFT, στατιστικά μαθημένες φάσεις σχέσεων τύπου RotatE, παράμετρο τάξης Kuramoto, μηχανή ShipMode με τέσσερις μόνιμες καταστάσεις και χωριστή ενέργεια rollback, ατομική whitelist BUNKER 99,99%, καταλόγους Canon και Boldness, ακριβή κατανομή Shapley για μικρούς συνασπισμούς, αλυσίδα κατακερματισμού προέλευσης και DAG συν-ανακάλυψης με διπλή anti-Sybil άμυνα. Τα τελικά αρχεία αναφέρουν 309/309 δοκιμές πηγαίου κώδικα και 309/309 δοκιμές wheel. Τα ελεγχόμενα πειράματα δείχνουν μεγάλα αποτελέσματα στην καταστολή poisoning, στην αύξηση αβεβαιότητας, στην ανάκαμψη rollback, στην ανίχνευση συνθετικών αντιφάσεων, στην εξάλειψη phantom royalties και στην προστασία Sybil. Ανεξάρτητες μετρήσεις έδειξαν περίπου 46–68,5% χαμηλότερο peak RSS, ενώ τρεις επαναλήψεις χρόνου παρέμειναν εντός του προϋπολογισμού 15%. Οι κυριολεκτικές μεταφορές Higgs και gematria απορρίπτονται· πραγματικά LLM, σημασιολογική στροβιλότητα, υδροδυναμική, moduli spaces, rollback βαρών, privacy και Byzantine consensus παραμένουν ανοικτές υποθέσεις.

## 8. Türkçe

Bu mimari sürüm ön baskısı, SVE Engine / CANTGBoost soyunun 19.0.0 sürümüne kadar olan öncelikli tekniğini, matematiksel tasarımını, uygulanmış mekanizmalarını, kontrollü deneylerini, olumsuz sonuçlarını ve açık hipotezlerini kayda geçirir. Mimari; ontolojiler ve fonksiyonel temsillerden yerel operatör geometrisine, belirsizlik tahminine, seçici kestirime, hayatta kalma durumlarına, veri kökenine ve ortak keşfe uzanan kanıt-kapılı bir zincir olarak düzenlenmiştir. v19; karmaşık faz gömmeleri, FFT tabanlı HRR bağlama/çözme, istatistiksel olarak öğrenilen RotatE-benzeri ilişki fazları, Kuramoto düzen parametresi, dört kalıcı durum ve ayrı rollback eylemi içeren ShipMode sonlu durum makinesi, örnek-bazlı %99,99 BUNKER beyaz listesi, Canon ve Boldness kayıtları, küçük koalisyonlar için tam Shapley atfı, hash-zincirli guestbook provenance ve iki katmanlı anti-Sybil korumalı ortak-keşif DAG’ı ekler. Korunan nihai sürüm günlükleri 309/309 kaynak testi ve 309/309 wheel testi bildirmektedir. Kontrollü deneyler; BUNKER poisoning bastırması, RESTRICTED belirsizlik şişirmesi, rollback kurtarma, sentetik çelişki algılama, phantom royalty giderimi ve Sybil savunmasında büyük etkiler göstermektedir. Bağımsız bellek ölçümleri yaklaşık %46–68,5 daha düşük tepe RSS rapor eder; üç v19 zaman tekrarı %15 overhead bütçesi içinde kalmıştır. Literal Higgs alanı ve gematria yorumları reddedilir; gerçek LLM grounding, semantik vortisite, hidrodinamik, moduli uzayları, ağırlık rollback’i, mahremiyet ve Byzantine consensus açık ve yanlışlanabilir hipotezlerdir.

## 9. Arabic

::: {dir="rtl"}
توثّق هذه المسودة الأكاديمية الخاصة بإصدار البنية المعمارية الفن السابق، والتصميم الرياضي، والآليات المنفذة، والتجارب المضبوطة، والنتائج السلبية، والفرضيات المفتوحة في سلسلة SVE Engine / CANTGBoost حتى الإصدار 19.0.0. تُنظَّم البنية كسلسلة محكومة بالأدلة تبدأ من الأنطولوجيات والتمثيلات الدالية، وتمر بالهندسة المحلية للمؤثرات وتقدير عدم اليقين والتنبؤ الانتقائي، وتنتهي بحالات البقاء، وتتبع المصدر، والاكتشاف المشترك. يضيف الإصدار 19 تضمينات طور مركبة، وربط وفك HRR بواسطة FFT، وأطوار علاقات شبيهة بـ RotatE تُتعلَّم إحصائياً، ومعامل ترتيب كوراموتو، وآلة حالات ShipMode ذات أربع حالات دائمة مع فعل rollback منفصل، وقائمة سماح BUNKER بنسبة 99.99% لكل عينة، وسجلي Canon وBoldness، وإسناد Shapley دقيق للائتلافات الصغيرة، وسجل مصدر متسلسل بالتجزئة، ورسم DAG للاكتشاف المشترك مع دفاع anti-Sybil ثنائي المستوى. تُظهر السجلات النهائية نجاح 309 من 309 اختبارات للمصدر و309 من 309 اختبارات للحزمة wheel. وتُظهر التجارب المضبوطة تأثيرات كبيرة في كبح poisoning، وتوسيع عدم اليقين في الوضع المقيد، والتعافي بعد rollback، وكشف التناقضات الاصطناعية، وإزالة العوائد الوهمية، ومقاومة Sybil. وتشير قياسات مستقلة للذاكرة إلى انخفاض peak RSS بنحو 46% إلى 68.5%، بينما بقيت ثلاث إعادات لقياس الزمن ضمن ميزانية overhead البالغة 15%. تُرفض التفسيرات الحرفية لحقل هيغز والجِمَطْرِيَا، وتبقى نمذجة LLM الواقعية والدوامات الدلالية والهيدروديناميك وفضاءات moduli وrollback للأوزان والخصوصية والإجماع البيزنطي فرضيات مفتوحة قابلة للتكذيب.
:::

## 10. 中文（简体）

本架构发布预印本记录 SVE Engine / CANTGBoost 发展谱系截至 19.0.0 版的既有技术、数学设计、已实现机制、受控实验、负面结果与开放假设。系统被组织为一条证据门控链：从本体与函数表示出发，经过局部算子几何、不确定性估计和选择性预测，进入生存状态控制、数据来源追踪与共同发现。v19 新增复数相位嵌入、基于 FFT 的 HRR 绑定/解绑、统计学习的 RotatE 式关系相位、Kuramoto 序参量、具有四个持久状态和独立 rollback 动作的 ShipMode 有限状态机、逐样本 99.99% BUNKER 白名单、Canon 与 Boldness 账本、小规模联盟的精确 Shapley 归因、哈希链访客簿来源引擎，以及带双层 anti-Sybil 防护的共同发现 DAG。最终保留的发布日志报告源代码测试 309/309 通过、安装 wheel 测试 309/309 通过。受控实验在 BUNKER 中毒抑制、RESTRICTED 不确定性膨胀、rollback 恢复、合成矛盾检测、虚假版税消除和 Sybil 防御方面显示出较大效应。独立内存测量显示峰值 RSS 约下降 46%–68.5%；三次 v19 计时重复均保持在 15% overhead 预算内。论文明确拒绝字面化的 Higgs 场和 gematria 解释，并把真实 LLM grounding、语义涡旋、流体动力学、模空间相位类、权重回滚、隐私和拜占庭共识列为可证伪的开放任务，而非既成成果。

## 11. Lingua Latina

Hoc praelo academico editionis architectonicae ars prior, constructio mathematica, mechanismi effecti, experimenta moderata, eventus negativi atque hypotheses apertae stirpis SVE Engine / CANTGBoost usque ad versionem 19.0.0 describuntur. Architectura quasi catena testimoniis custodita ordinatur: ab ontologiis et repraesentationibus functionalibus ad geometriam localem operatorum, aestimationem incertitudinis, praedictionem selectivam, status salutis, originem datorum et co-inventionem. Versio 19 addit embedding complexum phasium, vinculum et dissolutionem HRR per FFT, phases relationum RotatE more statisticis exemplis doctas, parametrum ordinis Kuramoto, automaton ShipMode quattuor statibus persistentibus cum actione rollback separata, indicem permissorum BUNKER 99.99 centesimarum pro singulis exemplis, libros Canon et Boldness, attributionem Shapley exactam coalitionibus parvis, librum hospitum nexu hash concatenatum, atque arborem DAG co-inventionis duplici tutela adversus Sybil. Tabulae finales 309 ex 309 probationibus fontis et 309 ex 309 probationibus wheel prosperis testantur. Experimenta moderata magnos effectus monstrant in veneno coercendo, incertitudine augenda, statu post rollback restituendo, contradictionibus syntheticis deprehendendis, mercedibus phantasticis tollendis et impetibus Sybil arcendis. Mensurae memoriae independentes summum RSS circiter 46–68.5 centesimis minuunt; tres repetitiones temporis intra limitem 15 centesimarum manserunt. Interpretationes litterales campi Higgs et gematriae reiciuntur; LLM vera, vorticitas semantica, hydrodynamica, spatia modulorum, regressus ponderum, tutela secreti et consensus Byzantinus hypotheses futuras manent.

## 12. 日本語

本アーキテクチャ・リリースのプレプリントは、SVE Engine / CANTGBoost 系譜の v19.0.0 までにおける先行技術、数学的設計、実装済み機構、統制実験、否定的結果、および未解決仮説を記録する。体系は、オントロジーと関数表現から、局所的な作用素幾何、不確実性推定、選択的予測、生存状態制御、プロヴェナンス、共同発見へ進む evidence-gated chain として構成される。v19 は、複素位相埋め込み、FFT による HRR bind/unbind、統計的に学習された RotatE 型関係位相、Kuramoto 秩序変数、4 つの永続状態と独立した rollback 動作を持つ ShipMode 有限状態機械、サンプル単位の 99.99% BUNKER whitelist、Canon/Boldness ledger、小規模連合に対する厳密 Shapley 帰属、ハッシュ連鎖型 guestbook provenance、二段階 anti-Sybil 防御を備えた共同発見 DAG を追加する。最終保存ログは source test 309/309、wheel test 309/309 の合格を示す。統制実験では、BUNKER poisoning 抑制、RESTRICTED 不確実性拡大、rollback 回復、合成矛盾検出、phantom royalty 除去、Sybil 防御に大きな効果が得られた。独立したメモリ測定では peak RSS が約 46–68.5% 低下し、3 回の v19 時間測定は 15% overhead 予算内に収まった。Higgs 場や gematria の文字通りの解釈は棄却し、実 LLM grounding、意味的渦度、流体力学、moduli space、重み rollback、privacy、Byzantine consensus は未検証の反証可能な課題として残す。

## 13. Español

Este preprint de la versión arquitectónica registra el estado de la técnica, el diseño matemático, los mecanismos implementados, los experimentos controlados, los resultados negativos y las hipótesis abiertas de la línea SVE Engine / CANTGBoost hasta la versión 19.0.0. La arquitectura se organiza como una cadena gobernada por evidencia: desde ontologías y representaciones funcionales hasta geometría local de operadores, estimación de incertidumbre, predicción selectiva, estados de supervivencia, procedencia y co-descubrimiento. v19 incorpora embeddings de fase compleja, bind/unbind HRR mediante FFT, fases relacionales tipo RotatE aprendidas estadísticamente, un parámetro de orden de Kuramoto, una máquina ShipMode de cuatro estados persistentes con una acción rollback separada, una whitelist BUNKER del 99,99% por instancia, registros Canon y Boldness, atribución Shapley exacta para coaliciones pequeñas, procedencia guestbook encadenada por hash y un DAG de co-descubrimiento con defensa anti-Sybil de dos niveles. Los registros finales conservados informan 309/309 pruebas de código fuente y 309/309 pruebas del wheel. Los experimentos controlados muestran efectos grandes en la supresión de poisoning, inflación de incertidumbre en RESTRICTED, recuperación rollback, detección de contradicciones sintéticas, eliminación de phantom royalties y defensa Sybil. Mediciones independientes de memoria indican una reducción aproximada del peak RSS del 46% al 68,5%; tres repeticiones temporales de v19 permanecieron dentro del presupuesto de overhead del 15%. Se rechazan las interpretaciones literales de campo de Higgs y gematría; el grounding de LLM reales, la vorticidad semántica, la hidrodinámica, los espacios de módulos, el rollback de pesos, la privacidad y el consenso bizantino permanecen como hipótesis abiertas y falsables.


# 1. Introduction and Epistemic Foundations

## 1.1. Purpose, contribution, and evidence boundary

This paper is an architecture-release preprint and prior-art registry for the SVE Engine / CANTGBoost research program through version 19.0.0. It is neither a claim of external state of the art nor a patentability opinion. Its purpose is narrower and, in an epistemic sense, stricter: to state what the project proposes, what it actually implements, what it has tested under controlled conditions, what it has rejected, and what remains an explicitly falsifiable backlog. The governing source is the audited *SVE Engine / CANTGBoost v19.0 Map of Scientific-Architectural Ideas, Hypotheses, and Decisions* [@kovnatsky2026map], supplemented by the supplied ANT v0.1 source and research-design logs [@kovnatsky2026antv01].

The source registry uses six evidence labels:

| Label | Meaning in this paper |
|---|---|
| **[I] Implemented** | An executable API is reported in the release source. |
| **[V] Validated** | The mechanism is covered by tests and/or a controlled ablation with preserved metrics. |
| **[C] Conceptual** | A mathematically or architecturally stated idea without independent empirical confirmation. |
| **[B] Backlog** | Explicitly deferred; it must not be read as implemented. |
| **[R] Rejected/Replaced** | An earlier metaphor, hypothesis, or mechanism was discarded or operationally replaced. |
| **[L] Legal/License Draft** | A normative licensing intention that still requires a consistent repository update and legal review. |

This classification prevents the common failure mode in speculative AI architecture: a metaphor is introduced, later repeated as if it were an algorithm, and eventually reported as if it had been experimentally verified. In the present registry, the direction of travel is reversed. A metaphor may motivate a candidate observable, but it earns implementation status only through an explicit computation, a declared cost, a testable failure condition, and an ablation protocol.

A material audit correction must be made at the outset. The final v19 evidence is **309/309 passing source tests and 309/309 passing installed-wheel tests**, not 293/293. The number 293 describes an intermediate release state before the Co-Discovery Tree ledger was incorporated. Likewise, the ShipMode controller has four persistent states, not five: `CRUISING`, `RESTRICTED`, `BUNKER`, and `HALF_OPEN`. Rollback is a bounded action rather than a fifth persistent state. These corrections are not editorial details; they exemplify the paper's central claim that architecture should be described by executable state and preserved evidence, not by attractive naming.

The supplied corpus states that the prior audit covered 245 Python modules, approximately 45,601 source lines, 1,450 top-level classes or functions, and 254 non-empty docstrings across the SVE Engine, CANTGBoost, CANTE, BenchFactory, graph-bottleneck, and CANTGit surfaces [@kovnatsky2026map]. This manuscript does not independently re-run that repository audit in the present document-production session. It reports the release evidence as preserved by the source registry and clearly separates internal controlled evidence from external validation.

## 1.2. The “Wooden Rooster” state of AI

The “Wooden Rooster” image is drawn from the Zhuangzi tradition [@zhuangzi1968; @zhuangzi1981]. In the story, the fully trained fighting cock no longer reacts nervously to every stimulus; it appears carved from wood, while its internal readiness is complete. The project adopts this image as an architectural metaphor, not as a scientific theorem. A trustworthy decision system should not oscillate merely because its inputs are noisy, its observers disagree momentarily, or a single metric crosses a fragile threshold.

Operationally, the Wooden Rooster state is implemented through six disciplines:

1. **Hysteresis instead of reactive switching.** Entry and exit conditions differ; de-escalation requires sustained evidence.
2. **Abstention instead of forced speech.** The system may return `ABSTAIN` or `QUARANTINE` rather than fabricate certainty.
3. **Downgrade-only safety.** A later safety layer may preserve or reduce trust, but it cannot promote an already rejected sample.
4. **Provenance instead of anonymous aggregation.** Claims retain lineage, active contributors, and conflict history.
5. **Decay instead of permanent resentment.** Negative or exceptional memories have a half-life unless repeatedly confirmed.
6. **Invariants and calibrated tests instead of rhetorical confidence.** The decision must be tied to measurable quantities and a declared error budget.

The paradox is that apparent stillness requires more internal structure, not less. Hysteresis, witness calibration, process isolation, hash chains, phase coherence, and explicit rollback boundaries are all mechanisms for refusing impulsive certainty.

## 1.3. From ANT agents to an evidence-gated task operator

The early ANT formulation treated an optimization signal as a transient, provenance-carrying carrier rather than a passive tensor confined to a backward graph. In its polar form, an agent separates direction and log magnitude,

\[
 g = e^{\lambda}u, \qquad u\in S^{d-1}, \qquad \lambda=\log\|g\|,
\]

and interprets the model, data, and geometry as infrastructure over which the carrier travels [@kovnatsky2026antv01]. Later generations retained the separation between state, carrier, residual, and provenance while replacing several untested geometric claims with local, measured, and often tabular mechanisms. The resulting v19 architecture can be summarized as

\[
\begin{aligned}
\text{ontology}
&\rightarrow \text{functional representation}
\rightarrow \text{operator family}\\
&\rightarrow \text{evidence-selected metric}
\rightarrow \text{local canonical bases}\\
&\rightarrow \text{residual, drift, and tail evidence}
\rightarrow \text{Witness/Sentinel}\\
&\rightarrow \text{selective action}
\rightarrow \text{provenance, canon, and co-discovery}.
\end{aligned}
\]

This is not a single estimator. It is an *epistemic control plane* around heterogeneous estimators, reconstruction systems, and knowledge artifacts. The central design objective is not merely to maximize predictive accuracy. It is to make the path from observation to action auditable, downgradeable, reversible at the control level, and attributable at the knowledge level.

## 1.4. Main contributions of the v19 architecture release

The paper records the following principal contributions:

- a typed complex phase carrier with amplitude, phase, superposition, FFT HRR binding, learned relation rotations, and measurable synchronization;
- a selective-prediction stack combining cross-fitting, AdaHedge, low-rank consistency, RCPS, asymmetric conformal calibration, and extreme-tail evidence;
- an extreme-survival finite-state controller with hysteresis, per-instance BUNKER whitelisting, restricted presets, gradual recovery, and a bounded rollback action;
- separate Canon and Boldness ledgers, half-life decay, cross-stream promotion, and a Maternal Arbiter that distinguishes novelty from danger;
- a hash-chained Guestbook Provenance Engine with dynamic exact-Shapley attribution for small active groups and an explicit phantom-royalty metric;
- a Co-Discovery Tree represented as a value-conserving DAG, with calibrated exact/fork/dispute thresholds and a two-tier anti-Sybil gate;
- a reproducibility contract for peak-RSS measurement based on `spawn`, `ProcessPoolExecutor`, and `max_tasks_per_child=1`;
- an explicit registry of accepted, rejected, replaced, and open hypotheses.

# 2. Core Mathematical Architecture

## 2.1. A terminological note on “Dirackian” phase embeddings

The task specification uses the phrase **Dirackian Phase Embeddings**. No Dirac operator, spinor field equation, Clifford representation, or Dirac-spectrum module is reported in the v19 release. To avoid retrospective overclaiming, this paper retains *Dirackian* only as a project-local label for a typed carrier that separates amplitude, orientation, role, and provenance in a complex representation. It must not be interpreted as a derivation from the Dirac equation. A future Dirac-type operator would require an explicit domain, grading, self-adjointness conditions, spectrum, computational cost, and an ablation against the present complex-phase baseline.

The implemented object is

\[
 z_j=r_j e^{i\varphi_j}, \qquad r_j\ge 0, \quad \varphi_j\in[-\pi,\pi),
\]

where amplitude may encode feature strength or confidence and phase may encode contextual role or relative orientation. The representation is computational rather than ontological: it does not assert that meaning is physically quantum. Its value is that rotation, superposition, interference, and phase agreement become explicit operations.

For weights \(\alpha_k\ge 0\), a semantic “chord” is represented by

\[
 z_{\mathrm{sup}} = \frac{\sum_k \alpha_k z_k}{\sum_k \alpha_k+\varepsilon}.
\]

The magnitude of the resultant expresses coherence only relative to the representation and calibration protocol. A small resultant may indicate contradiction, orthogonal roles, cancellation caused by normalization, or a poor embedding. It is evidence, not truth.

## 2.2. FFT holographic binding and unbinding

Role-filler composition follows holographic reduced representation principles [@plate1995hrr]. Circular convolution is implemented efficiently in the Fourier domain:

\[
\operatorname{bind}(a,b)
=\mathcal F^{-1}\!\left(\mathcal F(a)\odot \mathcal F(b)\right).
\]

Given a bound vector \(c\) and a key \(b\), regularized unbinding is

\[
\operatorname{unbind}(c,b)
=\mathcal F^{-1}\!\left(
\frac{\mathcal F(c)\overline{\mathcal F(b)}}{|\mathcal F(b)|^2+\varepsilon}
\right).
\]

The denominator is not a cosmetic numerical patch. It records an epistemic boundary: frequencies at which the key has near-zero power do not contain recoverable information. The regularizer prevents silent division by zero, but it does not recreate absent spectral content. Therefore, exact reconstruction is claimed only up to floating-point precision and only where the key spectrum is sufficiently non-degenerate.

Binding is commutative and associative in this implementation. Those properties are convenient for superposition but are not always desirable for ordered language. Ordered structures require positional roles, noncommutative extensions, or an explicit sequence graph. The v19 mechanism should therefore be read as a robust algebraic primitive, not a complete compositional semantics.

## 2.3. Learned RotatE-style relation phases

RotatE represents relations as rotations in complex space [@sun2019rotate]. The v19 grounding module uses a corresponding coordinate-wise map,

\[
 P_r(z_h)=z_h\odot e^{i\theta_r},
\]

with the relation phase learned from observed head-tail pairs rather than assigned by symbolic numerology. For training pairs \((h_k,t_k)\),

\[
\theta_{r,j}
=\arg\left(\sum_k w_{k,j}
 e^{i(\varphi_{t_k,j}-\varphi_{h_k,j})}\right),
\qquad
w_{k,j}=|z_{h_k,j}|\,|z_{t_k,j}|.
\]

The grounding loss is

\[
L_{\mathrm{ground}}(h,r,t)=\|z_t-P_r(z_h)\|_2^2.
\]

This construction operationally replaces the rejected “gematria phase” proposal. The latter assigned a phase such as \(2\pi G/M\) without a causal or statistical identification procedure. In v19, relation phases are empirical circular means. Composition follows phase addition, while inverse relations use phase negation. These algebraic properties are inherited from the rotation representation; whether they correspond to natural-language entailment must be tested on an independently labeled corpus.

## 2.4. Kuramoto order parameter as an observable of agreement

For a set of complex voices \(z_k\), the implemented coordinate-wise order parameter is

\[
R_j=\frac{\left|\sum_k w_k z_{k,j}\right|}
{\sum_k w_k |z_{k,j}|+\varepsilon},
\qquad
R=\frac{1}{d}\sum_{j=1}^{d}R_j.
\]

This is related to the synchronization order parameter introduced in coupled-oscillator theory [@kuramoto1975], but here it is used as a static or windowed diagnostic over learned complex representations. The interpretation is operational:

- \(R\approx1\): constructive phase agreement;
- \(R\approx0\): cancellation or strong contradiction under the chosen representation;
- intermediate and unstable \(R\): unresolved hybrid structure.

`CoherenceMonitorV19` separates three outcomes: `constructive_interference`, `CONTRADICTION_DETECTED`, and `hybrid_unstable`. Default implementation values are a contradiction threshold of 0.3, a trailing variance threshold of 0.02, and a window length of 8. Validation experiments deliberately adapted the threshold to the synthetic scenario. These values are engineering defaults, not universal constants.

For two time-indexed voices, the phase-locking value is

\[
\mathrm{PLV}(a,b)=\left|\frac1T\sum_{t=1}^{T}
 e^{i(\varphi_a(t)-\varphi_b(t))}\right|.
\]

PLV provides a local pairwise relation complementary to global \(R\). It is the natural substrate for the backlog Vorticity Isolation Index, but v19 does not yet implement semantic vortices or hydrodynamics.

## 2.5. Observer panel, local operator geometry, and clustered JAD

The mature CANTGBoost control path does not depend on one monolithic predictor. It uses three observers—smooth, trend, and detail—evaluated under honest held-out rotations. Their outputs include a prediction \(\hat y_k\), uncertainty \(\hat\sigma_k\), and low-rank sensitivity sketches. AdaHedge with optional Fixed-Share aggregates the panel while adapting to nonstationarity. A target-blind Witness then uses already computed means, variances, conformity scores, residual summaries, consistency features, and drift evidence.

Heterogeneous operator families should not be forced into one global basis. The project therefore replaces global joint diagonalization with clustered local joint approximate diagonalization (JAD) [@cardoso1996jad]. Operators are first grouped using commutator stress,

\[
d_{\mathrm{comm}}(A,B)=
\frac{\|AB-BA\|_F}{\|A\|_F\|B\|_F+\varepsilon},
\]

and each approximately commuting family receives a local canonical basis. This avoids an identified misspecification: global JAD can create an artificial compromise basis across modalities or operator families that do not share eigenvectors.

Principal angles, projector differences, Gram volume, purity, and low-rank disagreement characterize local consistency. Grassmannian trajectories [@edelman1998] describe changes in subspaces rather than individual basis vectors, reducing sensitivity to arbitrary within-subspace rotations. These quantities are Casimir-*like* only in the informal sense of being invariant under selected coordinate changes. Literal Lie-algebraic Casimir operators are not implemented and remain conceptual backlog.

## 2.6. RCPS Witness and conformal uncertainty

The Witness selects a threshold from a finite candidate set. For each candidate, an upper Clopper-Pearson bound [@clopper1934] on false admission is required to satisfy

\[
U_{\mathrm{CP}}(e,n;\delta_{\mathrm{local}})\le\alpha_{\mathrm{fp}},
\qquad
\delta_{\mathrm{local}}=\frac{\delta}{|\mathcal T|}.
\]

The default contract uses \(\alpha_{\mathrm{fp}}=0.05\), \(\delta=0.05\), `minimum_allow=16`, and Bonferroni correction over threshold candidates. If no threshold satisfies the bound, `ALLOW` is statistically unreachable. This is a feature, not an error. It explains why several v19 ablations measure **non-abstain rate** or uncertainty width instead of `ALLOW` rate: an identically empty `ALLOW` set is not an informative response variable.

The conformal layer is based on finite-sample predictive inference [@vovk2005algorithmic] and risk-controlling prediction sets [@bates2021rcps]. v17 added asymmetric left/right calibration. Covariate-shift weighting is enabled only when the project’s gate confirms a KS-detected shift, false-discovery-rate correction, a minimum practical effect, and a defensible density-ratio estimate. Detecting distributional change is not the same as proving that a given set of weights is valid.

## 2.7. Extreme-value evidence and data starvation

Tail evidence is derived from residuals rather than substituted for the predictive model. For ordered positive residual magnitudes, the Hill estimator [@hill1975] is

\[
\hat\xi_H=\frac1k\sum_{j=1}^{k}
\log\frac{X_{(n-j+1)}}{X_{(n-k)}}.
\]

Generalized Pareto tail fitting is motivated by classical peaks-over-threshold theory [@balkema1974; @pickands1975]. In the architecture, EVT is a feature for Witness, Sentinel, and survival control. A data-starvation gate prevents the system from fitting a heavy-tail story from a handful of extremes. v17 fixed a tautological implementation bug in which the starvation contract had evaluated true in both starved and non-starved regimes; v19 inherits the corrected semantics.

# 3. Extreme Survival and Navigation

## 3.1. Conceptual five-mode map versus executable state machine

The design literature uses five navigation metaphors—cruising, submersion, flight, teleportation, and bunker. The executable controller intentionally contains only four persistent states:

| Conceptual name | Executable mechanism | Operational purpose |
|---|---|---|
| Cruising | `ShipMode.CRUISING` | Normal selective prediction. |
| Submersion | `ShipMode.RESTRICTED` | Reduce or disable an untrusted raw channel and inflate caution. |
| Flight | `ShipMode.HALF_OPEN` | Limited trial recovery after an incident. |
| Teleportation | `attempt_rollback()` | One-shot return to a verified control checkpoint. |
| Bunker | `ShipMode.BUNKER` | Maximum abstention with an ultra-conservative whitelist. |

The separation between state and action is a safety property. A persistent `ROLLBACK` state could become a new uncontrolled branch. `attempt_rollback()` instead performs a bounded transition and records its outcome. It restores the controller mode, not model weights. Weight-level rollback remains an open integration problem requiring a CANTGit-like checkpoint graph, serialized model states, compatibility guards, and provenance.

## 3.2. Hysteresis and asymmetric recovery

Three mechanisms suppress flapping:

1. entry and exit thresholds are separated;
2. de-escalation requires a `sustain_window` of favorable readings;
3. `min_dwell` prevents immediately reversing a transition.

Escalation is immediate; recovery is gradual. This asymmetry encodes a cost model: failing to detect an active threat is more expensive than remaining cautious for an extra step. The policy is therefore not symmetric thresholding but a finite-state decision under unequal false-negative and false-positive costs.

A threat vector can be summarized as

\[
S=0.5\,\xi_{\mathrm{Hill}}
 +0.25\,H_{\mathrm{rotor}}
 +0.25\,N_{\mathrm{gradient}},
\]

where inputs are reused scalar readings rather than recomputed heavy features. This follows the system-wide rule *reuse, do not recompute*.

## 3.3. Restricted presets

`RESTRICTED` is not one generic degradation mode. At least two presets are distinguished:

- `RAW_OFF`, used when raw-channel or gradient noise dominates;
- `META_ONLY`, used when rotor or aggregator entropy dominates.

Sigma inflation is applied at the batch level so that the survival mode has a measurable effect even when the ordinary `ALLOW` set is empty. The controlled experiment tests the operational consequence—larger uncertainty—rather than relying on a symbolic state transition alone.

## 3.4. The 99.99% ultra-conformal BUNKER

In BUNKER, an individual row avoids downgrade to `ABSTAIN` only if

\[
p_{\mathrm{credible}}(x_i)\ge0.9999.
\]

The condition is applied **per instance**, not to the batch average. One highly credible row cannot carry a low-credibility neighbor through the gate. The threshold is an emergency engineering policy, not a universal posterior probability of truth. Its empirical purpose is to collapse non-abstention under poisoning while preserving a narrowly defined escape route for exceptionally credible observations.

The BUNKER experiment uses non-abstain rate because the ordinary RCPS `ALLOW` set can legitimately be empty. The candidate reduced the rate from 0.293 to 0.000 over ten paired seeds, with FDR-adjusted \(p=4.68\times10^{-7}\) and Cohen's \(d=3.89\).

## 3.5. Canon, Boldness, and the Maternal Arbiter

A single memory store creates two symmetric risks. If every anomaly enters the canon, the canon becomes unstable. If every anomaly is discarded, rare but valid discoveries are lost. v19 therefore uses two ledgers:

- **Canon Ledger:** accepted and repeatedly supported knowledge;
- **Boldness Ledger:** rare, suspicious, potentially valuable precedents that have not earned canon status.

A `SuspicionFlag` requires three simultaneous conditions: a sufficiently large Hill index, a deadlock, and high “humming” entropy. A tail signal alone does not justify a bold step.

Boldness entries decay according to

\[
w(t)=w_0 2^{-\Delta t/t_{1/2}}.
\]

Promotion into Canon requires confirmations from distinct streams, a statistically significant paired improvement, Benjamini-Hochberg FDR correction [@benjamini1995], and protection against counting the same stream more than once.

The Maternal Arbiter authorizes exploration only within an intermediate tail band:

\[
\text{uninteresting tail}<\hat\xi_H<\text{dangerous tail}.
\]

Below the band, novelty is not evidenced; within it, a controlled bold step may be allowed; above it, rollback is required. The arbiter proposes the action but does not execute rollback itself.

# 4. Data Provenance and Ethical Economy

## 4.1. Guestbook Provenance Engine

`ProvenanceLineageLedgerV19` models knowledge as a sequence of visits rather than an anonymous aggregate. Each `GuestVisit` participates in an append-only hash chain. BLAKE3 is used when the optional package is available; SHA-256 is the dependency-free fallback. The ledger stores the latest known phasor state of each contributor and includes only active guests in current attribution.

This design has two epistemic advantages. First, a claim retains a history of who contributed under which state. Second, current reward shares are not blindly copied from a past coalition after participants leave or join.

## 4.2. Exact Shapley attribution and the V/K principle

The ethical baseline for simultaneous independent co-discovery is

\[
V_i=\frac{V}{K}.
\]

The implemented allocation is more general. For active participant set \(N\), the Shapley value is [@shapley1953]

\[
\phi_i(v)=\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(|N|-|S|-1)!}{|N|!}
\left[v(S\cup\{i\})-v(S)\right].
\]

The implementation enumerates marginal contributions over all permutations and is limited to \(n\le8\) active participants. Approximate Shapley with confidence intervals is backlog.

Three attribution cases are distinguished:

1. **Independent knowledge.** A departed contributor receives no current share; an active independent contribution can receive the current value.
2. **Inherited Spin.** Inheritance is estimated from observed incremental contribution relative to the historical signal; no fixed 80/20 rule is used.
3. **Synchronous dissonance.** A wrapped phase difference of approximately 160 degrees or more triggers a request for the latest lineage phasor and routes the case toward BUNKER.

The phantom royalty rate is

\[
R_{\mathrm{phantom}}
=\frac12\sum_i|s_i^{\mathrm{naive}}-s_i^{\mathrm{actual}}|.
\]

It measures value that would have been misattributed if old Shapley shares were reused after coalition membership changed. In the controlled attestation experiment, the rate fell from 0.557 to 0.000, with FDR-adjusted \(p=8.19\times10^{-12}\) and \(d=5.27\).

## 4.3. Co-Discovery Tree as a value-conserving DAG

A `PatternNode` supports four outcomes:

- multi-tenant ownership for an exact match;
- a DAG fork for a partial match with measurable metric gain;
- a separate disputed node for ambiguous similarity without gain;
- an explicit merge only through `merge_disputed_nodes()`.

Synthetic calibration uses an exact threshold of 0.997, a fork threshold of 0.90, a high-confidence behavioral Sybil threshold of 0.90, and a moderate behavior-plus-infrastructure threshold of 0.75. These are not universal biometric constants.

Within an `equal_window_days` interval, co-owners receive equal raw weight. Afterward, a first-discovery premium grows asymptotically but does not become an absolute monopoly. The decay timescale is derived from the median spacing between discoveries.

Each fork divides value between parent and child without duplication, preserving

\[
\sum_i V_i=V_{\mathrm{node}}.
\]

Historical payouts are not rewritten. Appeals and merges operate forward in time.

## 4.4. Anti-Sybil defense as a learned correction

The first gate required both infrastructure collision and high phase correlation. The ablation exposed a structural weakness: the first bot on fresh infrastructure passed, producing a Sybil success rate of 0.2. The repaired gate is two-tiered:

1. behavioral phase correlation at or above 0.90 blocks independently of infrastructure;
2. correlation at or above 0.75 blocks when infrastructure also collides.

The repeated test covered ten seeds with five bots per seed. The final Sybil success rate was 0.0, and stolen royalty fell from 1.0 to 0.0. This history is important: the anti-Sybil mechanism is not presented as obvious from first principles; it is a correction discovered by an adversarial ablation.

## 4.5. CANTGit as the missing version-control substrate

CANTGit v0.3.0 treats an ontology as a branch, a knowledge-map snapshot as a commit, a semantic conflict as an explicit residual, and an unsafe merge as quarantine [@cantgit2026]. It stores `.antcolony` snapshots and `.deltacolony` changes. In v19 it remains a separate prototype, not the runtime storage engine. Its future role is to supply weight-level rollback, branchable Canon histories, signed attestations, and federated knowledge-map transport.

The key distinction is that merge produces a proposal, not automatic truth. A conflict is preserved as evidence rather than averaged away.

# 5. Formal Hypothesis Registry & Empirical Testing Protocol

## 5.1. Registry rules

Every hypothesis receives an identifier, a status, a measurable outcome, and an explicit boundary. A validated internal hypothesis is not automatically an externally general result. The registry uses three publication groups:

1. **Verified & Accepted Hypotheses:** supported by preserved controlled evidence and the release gate.
2. **Rejected / Replaced Hypotheses:** earlier ideas that were falsified, misspecified, redundant, or replaced by an operational mechanism.
3. **Backlog & Open Hypotheses:** mathematically or architecturally stated proposals lacking implementation or external evidence.

“Accepted” means accepted into the architecture release under the stated evidence boundary. It does not mean proved universally.

## 5.2. Empirical testing protocol

The project protocol has the following stages:

1. **Predeclare the comparison.** Identify baseline, candidate, metric, expected direction, seed count, and stopping rule.
2. **Use paired evidence where possible.** Baseline and candidate are evaluated on matched seeds or scenarios.
3. **Separate statistical from practical significance.** Report adjusted \(p\)-values and an effect size such as Cohen's \(d\) [@cohen1988].
4. **Correct multiple comparisons.** Benjamini-Hochberg FDR is used for families of candidate hypotheses; Bonferroni correction remains in the finite RCPS threshold search where family-wise control is intended.
5. **Preserve zero-variance cases.** When the baseline is exactly constant, an infinite standardized effect is reported as a degeneracy, not as a numerically precise magnitude.
6. **Preserve negative results.** Failed coverage, regressions, noisy timing, and rejected mechanisms remain in the release evidence.
7. **Avoid p-value tuning.** Thresholds used to generate labels or actions must not be repeatedly adjusted against the same final test set. Synthetic thresholds are labeled scenario-specific.
8. **Isolate memory experiments.** Each baseline/candidate seed pair runs in fresh spawned processes with one task per child.
9. **Gate architecture changes.** A candidate enters the release only if the declared gate passes and no significant regression violates a protected metric.
10. **Distinguish internal and external validity.** Synthetic contradiction labels, Cauchy poisoning, and small coalition games cannot establish performance on natural-language hallucinations, real adversaries, or large federations.

## 5.3. Verified and accepted hypotheses

### 5.3.1. Reconstruction and evidence contract inherited from v17

| ID | Hypothesis | Evidence | Status boundary |
|---|---|---:|---|
| H17-R1 | Enriched reconstruction residuals predict failure better than MSE alone. | mean \(\Delta\)AUROC = 0.4892; one-sided \(p=1.08\times10^{-6}\). | Accepted for controlled five-seed data. |
| H17-R2 | Shared-latent alignment improves paired reconstruction. | Relative improvement = 0.9803. | Accepted for synthetic paired data. |
| H17-R3 | Calibration-only Pareto selection improves RMSE. | RMSE gain = 0.09460. | Accepted as evidence; deployment remains off by default. |
| H17-R4 | Entropy monitoring detects controlled abrupt drift rapidly. | Mean delay = 1.0 step. | Accepted for the controlled generator. |
| H17-N1 | Full target coverage was achieved. | Mean coverage = 0.8771, below lower target 0.885. | **Rejected as achieved; negative result preserved.** |

### 5.3.2. Monotonic Pareto Gate inherited from v18

| Scenario | N | Relative \(\Delta\)AUROC | FDR-adjusted \(p\) | Cohen's \(d\) | Fit overhead | Peak RSS change |
|---|---:|---:|---:|---:|---:|---:|
| Clean | 43 | +6.92% | \(3.52\times10^{-12}\) | 1.49 | +2.18%* | -46.2% |
| Heavy-tailed regression | 24 | +2.62% | \(1.12\times10^{-5}\) | 1.11 | +5.33%* | -46.8% |
| Gradual drift | 13 | +6.44% | \(4.88\times10^{-4}\) | 1.65 | -0.23% | -55.4% |

\*The overhead estimates were statistically indistinguishable from zero at the available sample sizes and were not used as a blocking denominator. An independent repetition produced median peak RSS change of -68.5%. The defensible memory statement is therefore a preserved range of approximately **-46% to -68.5%**, not a single universal percentage.

### 5.3.3. v19 survival, grounding, attestation, and co-discovery

| ID | Controlled test | N | Baseline → Candidate | FDR-adjusted \(p\) | Effect |
|---|---|---:|---:|---:|---:|
| H19-S1 | BUNKER under poisoning | 10 | non-abstain 0.293 → 0.000 | \(4.68\times10^{-7}\) | \(d=3.89\) |
| H19-S2 | RESTRICTED under OOD shock | 10 | mean sigma 0.190 → 0.284 | 0.00152 | \(d=1.27\) |
| H19-S3 | Rollback after cascading regression | 10 | non-abstain 0.000 → 0.294 | 0.00117 | \(d=1.00\) |
| H19-B1 | Boldness access discipline | 10 | typical access 0%; promoted 0% → 100% | Acceptance criteria | Not standardized |
| H19-G1 | Synthetic contradiction grounding | 10 | recall 0.0 → 1.0 | reported 0 | Infinite because baseline variance is zero |
| H19-A1 | Guestbook attestation | 15 | phantom royalty 0.557 → 0.000 | \(8.19\times10^{-12}\) | \(d=5.27\) |
| H19-C1 | CoDiscovery / five bots per seed | 10 | stolen royalty 1.0 → 0.0; Sybil success 0.0 | reported 0 | Infinite because baseline variance is zero |

The v19 architecture gate passed, with zero of six protected comparisons showing a significant regression. Boldness acceptance criteria passed, and median fit-plus-predict overhead remained within the declared 15% budget in all three preserved code-identical repetitions.

## 5.4. Rejected or replaced hypotheses

| ID | Original idea | Status | Operational replacement or reason |
|---|---|---|---|
| R-C1 | Literal Higgs field of meaning. | Rejected. | No working mathematical bridge; replaced by measurable Kuramoto order parameter \(R\), phase variance, and finite-state control. |
| R-C2 | Gematria phase \(2\pi G/M\). | Rejected. | Numerological assignment lacks causal identification; replaced by statistically learned RotatE relation phase. |
| R-C3 | Four-tier quantum ontological decoherence as a new engine. | Rejected as separate mechanism. | Data/sketch, invariant, calibrated prediction, observer, Witness, and Sentinel layers already instantiate the useful decomposition. |
| R-C4 | Instanton or pseudo-Riemannian tunnelling. | Rejected/backlog. | No testable computational operator or evidence advantage. |
| R-G1 | Global JAD for heterogeneous modalities. | Rejected. | Replaced by clustered local JAD after commutator-based grouping. |
| R-G2 | Raw Ricci/Ollivier curvature in the core hot path. | Rejected for core. | Retained only as separately measured graph-bottleneck analysis. |
| R-M1 | Automatic semantic truth after merge. | Rejected. | CANTGit merge produces a proposal; residual conflicts remain explicit and unsafe merges are quarantined. |
| R-M2 | Eternal negative knowledge. | Rejected. | Replaced by half-life decay and repeated-evidence promotion. |
| R-A1 | Cached Shapley shares across changing guest composition. | Rejected. | Recompute over the current active coalition; measure phantom royalty explicitly. |
| R-S1 | Infrastructure collision **and** phase correlation as the only Sybil condition. | Rejected by ablation. | Two-tier gate: near-identical behavior blocks alone; moderate behavior blocks with infrastructure collision. |
| R-R1 | RCPS `ALLOW` rate as the universal survival metric. | Replaced. | When RCPS legitimately yields no ALLOW threshold, use non-abstain rate, sigma, coverage, or risk-width measures that remain informative. |
| R-F1 | Five persistent ShipMode states. | Replaced by executable semantics. | Four persistent states plus a separate bounded rollback action. |
| R-L1 | “-0.67% overhead” as a stable performance constant. | Rejected as overprecise. | Three repetitions were -0.67%, -9.2%, and +11.2%; the supported claim is only that all remained within the 15% budget. |

## 5.5. Backlog and open hypotheses

| ID | Hypothesis | Required falsification protocol |
|---|---|---|
| B-MOD | Moduli-space phase classes, for example \(\mathbb H/SL(2,\mathbb Z)\). | Define equivalence, invariant, cost, and a task where moduli representation beats circular phase geometry. |
| B-VII | Vorticity Isolation Index. | Build PLV graph, compare intra-/extra-community locking and persistence, test echo-chamber prediction against graph baselines. |
| B-HYD | Hydrodynamics of semantic vortices. | Define circulation, divergence, viscosity/decay, and distinguish specialization from pathological isolation. |
| B-LLM | Real LLM textual grounding. | Use an independently labeled contradiction/hallucination corpus and compare against embedding cosine, NLI, and calibrated classifiers. |
| B-ADV | Real adversarial harness. | Add poisoning, evasion, backdoor, and adaptive attacks beyond constructed Cauchy rows. |
| B-CDI | Scalable CoDiscovery index. | Replace \(O(n)\) scan with exact-preserving hash/LSH/ANN retrieval and audit false matches. |
| B-WRB | Weight-level rollback. | Integrate signed model checkpoints, compatibility guards, recovery accuracy, and provenance integrity. |
| B-SHA | Approximate Shapley for large coalitions. | Sample permutations with reproducible seeds, confidence intervals, and approximation-error bounds. |
| B-PRV | Formal privacy and Byzantine resistance. | Add cryptographic identity, differential privacy accounting, adversarial consensus, and red-team evaluation. |
| B-CAS | Literal Casimir invariants. | Define Lie algebra/action and test drift prediction against projector and principal-angle baselines. |
| B-DIR | Genuine Dirac/Clifford phase operator. | Define operator domain, spectrum, discretization, cost, and benefit over complex rotations. |

The proposed Vorticity Isolation Index is

\[
VII(C)=
\frac{\overline{\mathrm{PLV}}_{\mathrm{in}}(C)
-\overline{\mathrm{PLV}}_{\mathrm{out}}(C)}
{\overline{\mathrm{PLV}}_{\mathrm{in}}(C)
+\overline{\mathrm{PLV}}_{\mathrm{out}}(C)+\varepsilon}
\cdot \operatorname{persistence}(C).
\]

It is included to make the backlog precise enough to reject. No v19 test implements it.

# 6. Experimental Rigor and Benchmark Results

## 6.1. Automated verification

The final preserved release evidence is:

| Artifact | Source tests | Installed-wheel tests |
|---|---:|---:|
| v17 | 156/156 | 156/156 |
| v18 candidate | 238/238 | Preserved wheel; main report emphasizes source re-run |
| v19 final | **309/309** | **309/309** |
| CANTGit v0.3 | 18/18 | Clean-wheel smoke pass |

The v19 number supersedes the intermediate 293-test state. Test count alone is not scientific validation, but parity between source and installed wheel reduces the risk that a packaged release omits code, assets, or dependency declarations used by the source tests.

## 6.2. Process-isolated memory protocol

`resource.getrusage(...).ru_maxrss` is a process-wide high-water mark. It cannot decrease after an earlier seed creates a large allocation. Measuring multiple candidates in one process contaminates later differences. The v19 protocol therefore uses:

- multiprocessing context `spawn` rather than `fork`;
- `ProcessPoolExecutor`;
- `max_tasks_per_child=1`;
- a fresh process for each baseline/candidate seed measurement.

On macOS, `fork` after Accelerate/BLAS initialization reproducibly caused segmentation faults in the reported environment. `spawn` isolates thread-pool state. `max_tasks_per_child=1` is part of the measurement contract rather than an optimization parameter.

This method still does not turn `ru_maxrss` into an allocator-level profiler. Operating-system noise, shared libraries, and machine contention remain. Consequently, the paper reports a range and independent repetitions rather than a false point estimate.

## 6.3. Peak-RSS findings

The v18 controlled scenarios showed peak-RSS reductions of 46.2%, 46.8%, and 55.4%. A separate repeat reported a median reduction of 68.5%. The defensible empirical range is thus approximately **46% to 68.5% lower peak RSS** under the preserved protocols. The frequently repeated shorthand “50% to 68%” is a rounded summary; the table retains exact reported values.

The likely architectural causes include codec bypass for already compatible representations, lower duplication of intermediate observer state, and process-corrected accounting. The evidence demonstrates reduced measured high-water memory in the tested paths, not a universal bound for every allocator, platform, or workload.

## 6.4. Wall-clock overhead

Three v19 repetitions without code changes produced median fit-plus-predict deltas of

\[
-0.67\%,\qquad -9.2\%,\qquad +11.2\%.
\]

The first number cannot be promoted as the “true overhead.” Timing noise is large enough to change the sign. The supported statement is that all three preserved runs were within the declared \(\le15\%\) budget. Future work should add CPU-time, energy, allocator-level memory, and pinned-load measurements.

## 6.5. Interpretation of effect sizes and degenerate baselines

Cohen's \(d\) is meaningful when the paired differences have non-zero dispersion. For synthetic grounding and CoDiscovery, the baseline was exactly constant and the candidate perfectly changed every seed. A standardized effect then diverges. The release reports “infinite due to zero baseline variance,” not an arbitrarily large finite number. Likewise, a reported \(p=0\) should be understood as numerical underflow or exact degeneracy in the test implementation, not a metaphysical probability of zero.

## 6.6. What the benchmark does not establish

The v19 benchmark does **not** establish:

- reduced hallucination in real LLMs on natural-language corpora;
- robustness to a complete adaptive adversary;
- a universal interpretation of low resonance as falsehood;
- model-weight rollback;
- formal differential privacy;
- Byzantine-safe global consensus;
- universal ontology alignment;
- state-of-the-art predictive performance on public external benchmarks;
- completion of the v17 external multimodal Definition of Done.

Synthetic contradiction labels are known by construction. Cauchy poisoning is a useful stressor but not equivalent to an adversarial campaign. Grounding and attestation are standalone modules and are not presented as if they were already fused into every tabular prediction.

# 7. Licensing and Open Prior Art

## 7.1. Current factual license state

The current repository license is reported as:

> S.V.E. Meta-License v4.0 / CC BY-NC-SA 4.0 + Symmetric Addendum. Research use, inspection, reproduction, and non-commercial adaptation are permitted with attribution and share-alike.

It does **not** yet contain the complete GNU GPL version 3 text, a complete patent-retaliation clause, or a fully reviewed anti-enclosure provision. This distinction is legally material.

## 7.2. Proposed dual-layer publication design

Subject to repository consistency and legal review, the intended structure is:

1. **Code layer:** GPLv3-or-later [@gplv3] for executable source and derivative software.
2. **Research/documentation layer:** CC BY-NC-SA 4.0 [@ccbyncsa40] for the manuscript, diagrams, protocols, and research maps.
3. **SVE Symmetric Addendum:** provenance preservation, reciprocal auditability, anti-enclosure duties, and access to verification formats.

A dual-layer release must specify exactly which files belong to which layer, how generated artifacts are treated, whether model weights are code or data, and how incompatible downstream obligations are resolved. Until that mapping exists, this section records design intent rather than an operative legal conclusion.

## 7.3. Anti-enclosure and patent-retaliation intent

The anti-enclosure principle states that a downstream actor should not consume an open, auditable knowledge map and return a closed derivative that hides provenance while preserving upstream advantages. A publishable clause would require attribution, share-alike availability, access to provenance formats, and the community's right to inspect claims.

The prior-art publication also has a defensive purpose: public disclosure makes it harder to claim that the same architecture was previously unknown. This does not guarantee a patent-law outcome. A patent-retaliation or defensive-termination clause must be drafted consistently with the selected software and content licenses and reviewed by qualified counsel.

## 7.4. Tribute to Humanity

The normative declaration of the project is:

> Knowledge created at the intersection of human contributors, computational systems, and shared cultural sources should serve human development rather than exclusive control. Authors and co-discoverers should remain visible; errors should be reproducible; negative results should be preserved; and access to verification should not be enclosed.

This declaration is not an empirical hypothesis. Its architectural consequences are nevertheless concrete: append-only provenance, value conservation, explicit disputes, forward-only appeals, anti-Sybil protection, and the refusal to erase negative evidence.

# 8. Conclusion

SVE Engine / CANTGBoost v19.0.0 is best understood as an evidence-gated control and provenance architecture rather than a single predictive model. Its core mathematical additions—complex phase carriers, FFT holographic binding, learned relation rotations, and a Kuramoto-style coherence observable—provide measurable operations where earlier design discussions used physical or numerological metaphors. Its survival layer turns uncertainty into explicit state, with hysteresis, restricted operation, per-instance BUNKER whitelisting, gradual recovery, and a rollback boundary. Its knowledge layer separates canonical memory from bold anomalies, attributes active coalitions dynamically, and represents co-discovery as a value-conserving DAG with adversarially corrected anti-Sybil rules.

The strongest methodological result is not any individual percentage. It is the preservation of boundaries: 309/309 release tests supersede an intermediate count; four states supersede a five-state metaphor; a noisy timing range supersedes a flattering point estimate; learned phases supersede gematria; Kuramoto coherence supersedes a literal Higgs field; non-abstention supersedes an empty `ALLOW` rate; and open hypotheses remain open.

The architecture therefore offers a falsifiable research program. Real LLM grounding, semantic vortices, moduli-space phase classes, weight-level rollback, large-coalition Shapley approximation, privacy, Byzantine resistance, and external adversarial validation are not decorative future-work phrases. They are the conditions under which the next release can either earn a stronger claim or reject one.

# Appendices

## Appendix A. Version genealogy

| Layer | Central contribution | Representative surface | Evidence status |
|---|---|---|---|
| v1-v8 | Early colony, digestion, spectral/stability, multimodal adapters, memory, council, Witness prototypes | Reconstructed legacy surface; compatibility profile v8.8.8 | Reconstructed ancestry; no complete tagged snapshots |
| v9 | Geometric vision passport, moments, curvature and Hodge proxies | `vision_v9.py` | [I] |
| v10 | Known-storm restoration and packaged chaos experiments | `restoration_v10.py`, `v10_experiment.py` | [I] |
| v11 | Function-space diagnostics, predictive Sentinel, commutator stress | `function_space_v11.py`, `sentinel_v11.py` | [I][V] |
| v12 | Dynamic Sentinel, backbone adaptation, transactions, Sinkhorn | `sentinel_v12.py`, `bottlenecks_v12.py`, `functional_v12.py` | [I][V] |
| v13 | Supervised task registry, metrics, spherical encoders | `task_registry_v13.py`, `task_learning_v13.py` | [I][V] |
| v14/14.4 | Active learning, conformal, continual store, adaptive dictionaries, guarded acceleration | `*_v14.py`, `*_v144.py` | [I][V] |
| v15 | Three observers, AdaHedge, low-rank consistency, RCPS Witness, transactions | `observers_v15.py`, `arbiter_v15.py`, `witness_v15.py` | [I][V] |
| v16 | Likelihood mapper, EVT, weighted conformal, LinUCB, statistical contract | `likelihood_v16.py`, `tail_v16.py`, `meta_bandit_v16.py` | [I][V] |
| v17 | Multimodal reconstruction evidence, asymmetric conformal, Pareto, registry | `*_v17.py` | [I][V], core candidate |
| v18 | Dual-stream passport, monotonic Pareto gate, codec bypass, memory fix | `dual_stream_v18.py`, `v18_runtime.py` | [I][V], candidate |
| v19 | Survival FSM, complex resonance, Canon/Boldness, attestation, co-discovery | `*_v19.py` | [I][V], architecture release |

## Appendix B. v19 module-to-claim map

The user-specified core modules are summarized at interface level. This manuscript relies on the audited map for module-level statements; the standalone module files were not independently executed during typesetting.

| Module | Primary responsibility | Principal claims |
|---|---|---|
| `shipmode_v19.py` | Four-state survival FSM and rollback action | Hysteresis, dwell, sustain window, restricted presets, BUNKER whitelist. |
| `ledger_v19.py` | Canon, Boldness, promotion, decay, Maternal Arbiter | Rare-event preservation without canon contamination. |
| `resonance_grounding_v19.py` | Complex carrier, HRR, RotatE phases, Kuramoto/PLV | Measurable grounding and contradiction evidence. |
| `attestation_v19.py` | Guestbook lineage, active-coalition attribution | Hash chain, exact Shapley, inherited spin, phantom royalty. |
| `v19_runtime.py` | Downgrade-only integration surface | Orchestrates survival, witness, ledger, and provenance without fictitious promotion. |
| Co-Discovery ledger surface | Pattern DAG and anti-Sybil rules | Exact/fork/dispute semantics, time-decay equity, value conservation. |

## Appendix C. ShipMode transition contract

| Current state | Evidence | Action | Next state |
|---|---|---|---|
| CRUISING | Moderate threat | Restrict raw/meta path | RESTRICTED |
| CRUISING/RESTRICTED | Severe threat or contradiction | Enter ultra-conservative gate | BUNKER |
| BUNKER | Verified rollback checkpoint available | `attempt_rollback()` | Restored control state, not restored weights |
| BUNKER/RESTRICTED | Sustained favorable evidence and dwell satisfied | Limited trial | HALF_OPEN |
| HALF_OPEN | Stable favorable window | Resume | CRUISING |
| HALF_OPEN | Renewed threat | Immediate escalation | RESTRICTED or BUNKER |

## Appendix D. Reproducibility checklist

- [x] Final source test count reported as 309/309.
- [x] Final wheel test count reported as 309/309.
- [x] Intermediate 293 count identified and superseded.
- [x] Seed-level baseline/candidate comparisons preserved.
- [x] FDR-adjusted p-values and effect sizes reported where defined.
- [x] Zero-variance effect-size degeneracies labeled.
- [x] Memory measured in fresh spawned processes.
- [x] `max_tasks_per_child=1` included as a method condition.
- [x] Independent RSS range reported rather than one favorable number.
- [x] All three wall-clock repetitions reported.
- [x] Negative calibration and external-validation gaps retained.
- [x] License fact separated from proposed legal design.
- [ ] Independent third-party reproduction on a public repository.
- [ ] Real LLM contradiction corpus.
- [ ] Full adversarial benchmark.
- [ ] Allocator-level and energy profiling.

## Appendix E. Suggested Zenodo metadata

**Resource type:** Preprint / Technical report  
**Title:** *SVE Engine / CANTGBoost v19.0.0: Evidence-Gated Phase Geometry, Extreme-Survival Control, Provenance-Aware Co-Discovery, and an Open Prior-Art Registry*  
**Creator:** Artiom Kovnatsky, Independent Researcher  
**Version:** 19.0.0  
**Publication date:** 2026-08-02  
**Language:** English, with abstracts in thirteen languages  
**License note:** SVE Meta-License v4.0 / CC BY-NC-SA 4.0 + Symmetric Addendum as currently reported; proposed GPLv3-or-later code layer is not operative until repository files are updated and reviewed.  
**Keywords:** SVE Engine; CANTGBoost; CANTE; ANT; complex embeddings; holographic reduced representations; RotatE; Kuramoto synchronization; conformal prediction; RCPS; extreme value theory; finite-state safety; selective prediction; provenance; Shapley value; co-discovery; anti-Sybil; CANTGit; prior art.

## Appendix F. Source and claim boundary

The main structural source is the Russian-language v19 prior-art map [@kovnatsky2026map]. Earlier ANT sources and conversation exports provide design genealogy but are not treated as validation evidence. Numerical claims are taken from the final release evidence summarized in the audited map [@svev19evidence]. Where the task specification and audited source disagree, the audited source governs: 309 tests replace 293; four persistent states plus rollback replace five persistent states; the measured RSS range is approximately -46% to -68.5%; and “-0.67% overhead” is one repetition rather than a stable constant.

# References
