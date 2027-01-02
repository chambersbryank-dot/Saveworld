#!/usr/bin/env python3
"""Teacher sheet v2 (Dec 6, 2026 pilot, English only). Renders the new Tes-template structure into the
For Teachers block of a topic page, from data/teacher-sheets/en/<Page>.json.

Content uses semantic markup and ts-* class names so the teacher-page restyle can style it. A small standing
print rule (in a <style> the generator inserts) starts the Answer Key at the top of a new printed page, so
future sheets inherit that without editing shared CSS. The generated STANDARDS block is kept verbatim.
The For Teachers block stays between <!-- TEACHER:START --> and <!-- TEACHER:END -->, with id="teachers",
class "teacher-box" and a .teacher-actions paragraph, so batchb.js (print, email, ?sheet=1 view, related
sheets) keeps working unchanged.

Usage: python3 scripts/teacher-sheet-v2.py [Page.html ...]   (default: every file in data/teacher-sheets/en)
Idempotent."""
import json, re, sys, os, html, glob
from teacher_sheet_release import pdf_release_state
E = lambda s: html.escape(str(s), quote=True)
_CITE = re.compile(r'\s*((?:\[\d+\])+)')
_SEEN = {}   # citation number -> times cited so far in this render (ids ts-r<n>-<k>, for the back links in Sources)
# Dec 16, 2026: right-to-left editions (Arabic teacher sheets for the Jordan Teachers Library). render() sets the language
# from data["lang"]; every fixed label goes through tl(), which returns the English text unchanged for English sheets.
# In a right-to-left sheet, runs of Latin letters, numbers, formulas, units and URLs are kept left-to-right in <bdi dir="ltr">.
_LANG = ['en']
RTL = ('ar', 'he')
LBL = {'ar': {
    'Source {0}': 'المصدر {0}',
    'Name:': 'الاسم:', 'Date:': 'التاريخ:',
    'How this sheet was made and checked': 'كيف أُعدّت هذه الورقة وكيف رُوجعت',
    'Written and structured by Saving Planets, with SI support for research and first drafts. Every fact is traced to a numbered source in Sources and further reading. ':
        'كتبت Saving Planets هذه الورقة ونظّمتها، بدعم من أدوات الذكاء الاصطناعي في البحث والمسودات الأولى. كل معلومة مردودة إلى مصدر مرقّم في قسم «المصادر وقراءات إضافية». ',
    'Version {0}. Sources checked {1}. {2}': 'الإصدار {0}. رُوجعت المصادر في {1}. {2}',
    'Last reviewed': 'آخر مراجعة',
    'Sources last checked {0}. {1}': 'آخر مراجعة للمصادر: {0}. {1}',
    'At a glance': 'نظرة سريعة', 'Item': 'البند', 'Details': 'التفاصيل',
    'Big question and learning goals': 'السؤال الكبير وأهداف التعلّم', 'Big question:': 'السؤال الكبير:',
    'By the end of the lesson, students will be able to:': 'في نهاية الدرس، سيكون الطلاب قادرين على:',
    'Success criteria, in student words:': 'معايير النجاح، بكلمات الطلاب:',
    'Teacher background': 'خلفية للمعلّم', 'Words to teach': 'مفردات للتدريس',
    'Word': 'المفردة', 'Student-friendly meaning': 'المعنى بلغة يفهمها الطالب', 'Source': 'المصدر',
    'Common mistakes and how to fix them': 'أخطاء شائعة وكيف نصحّحها',
    'Skills students should already have:': 'مهارات يُفترض أن يمتلكها الطلاب:',
    'Lesson plan: {0} minutes': 'خطة الدرس: {0} دقيقة',
    'Stage': 'المرحلة', 'Minutes': 'الدقائق', 'What the teacher does': 'ما يفعله المعلّم', 'What students do and what you see': 'ما يفعله الطلاب وما تلاحظه',
    'Before class': 'قبل الحصة', 'If you have less time': 'إذا كان الوقت أقصر',
    'Optional hands-on extension': 'نشاط تطبيقي إضافي (اختياري)', 'Optional hands-on extension:': 'نشاط تطبيقي إضافي (اختياري):',
    'Support, challenge and access': 'الدعم والتحدّي وإتاحة الوصول', 'Need': 'الاحتياج', 'What to offer': 'ما يمكن تقديمه',
    'How to assess it': 'كيف نقيّم التعلّم',
    'How this helps save planets': 'كيف يساعد هذا في إنقاذ الكواكب', 'For people:': 'للناس:', 'For nature:': 'للطبيعة:',
    'How this lesson fits the standards': 'كيف يتوافق هذا الدرس مع المعايير',
    'Standard': 'المعيار', 'Official wording': 'النص الرسمي', 'How well it fits': 'درجة التوافق', 'What is and is not covered': 'ما يغطّيه الدرس وما لا يغطّيه',
    'The three dimensions of NGSS learning': 'الأبعاد الثلاثة للتعلّم في معايير NGSS',
    'Sources and further reading': 'المصادر وقراءات إضافية',
    'Each source was opened and checked on {0}. Source numbers match the superscript numbers on this sheet: select a number to jump here, and the arrow beside a source to return to the text. ':
        'فُتح كل مصدر وروجع في {0}. أرقام المصادر تطابق الأرقام المرتفعة في هذه الورقة: اختر رقمًا للانتقال إلى هنا، والسهم بجانب المصدر للعودة إلى النص. ',
    'Back to where source {0} is cited': 'العودة إلى موضع ذكر المصدر {0}', 'Back to the text': 'العودة إلى النص',
    '&ldquo;': '«', ',&rdquo;': '»،',
    'How this sheet is designed': 'كيف صُمّمت هذه الورقة', 'License and credits': 'الترخيص والإشادة',
    'On savingplanets.com': 'على موقع savingplanets.com',
    'Curriculum review': 'مراجعة المنهج', 'Review log': 'سجلّ المراجعة',
    'Step': 'الخطوة', 'Who': 'من قام بها', 'Notes': 'ملاحظات',
    'Draft and source check': 'المسودة ومراجعة المصادر', 'SI tools': 'أدوات الذكاء الاصطناعي',
    'Figures traced to the numbered sources.': 'الأرقام مردودة إلى المصادر المرقّمة.', ' Not yet checked by a person.': ' لم يراجعها شخص بعد.',
    'Fact check by a person': 'تدقيق المعلومات على يد شخص', 'Founder approval': 'موافقة المؤسس', 'Classroom trial': 'تجربة في الصف',
    'Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist)': 'فريق المناهج في Saving Planets (المؤسس المشارك؛ اختصاصي مناهج العلوم والتقنية والهندسة والرياضيات)',
    'Classroom use and curriculum fit.': 'الاستخدام في الصف والتوافق مع المنهج.', 'Not yet trialed.': 'لم يُجرَّب بعد.',
    'fact check': 'تدقيق المعلومات', 'curriculum review': 'مراجعة المنهج',
    'Reviewed by a person: {0} completed {1}.': 'روجعت على يد شخص: اكتمل {0} في {1}.',
    'Review by a person: pending.': 'المراجعة على يد شخص: قيد الانتظار.',
    'Reviewed by a person: {0}. In progress: {1}.': 'روجعت على يد شخص: {0}. قيد التنفيذ: {1}.',
    ', ': '، ', ' and ': ' و', '; ': '؛ ',
    'Tried this in class? Tell us how it went, or what to fix, through the Teachers and Schools section of the Contact page. Corrections are credited.':
        'هل جرّبت هذا الدرس في صفّك؟ أخبرنا كيف سار، أو ما الذي يحتاج إلى تصحيح، عبر قسم المعلمين والمدارس في صفحة التواصل. ننسب كل تصحيح إلى صاحبه.',
}}
LBL['ar']['Before release, the sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). They review and assist with curriculum buildout. They are not the authors of the science.'] = (
    'قبل النشر، يراجع فريق المناهج في Saving Planets (المؤسس المشارك؛ اختصاصي مناهج العلوم والتقنية والهندسة والرياضيات) هذه الورقة من حيث ملاءمتها للصف وتوافقها مع المنهج. '
    'يراجعون المنهج ويساعدون في بنائه، وليسوا مؤلفي المادة العلمية.')
LBL['ar']['Before release, every fact is checked by a person against its numbered source, and the sheet is approved by the Founder.'] = (
    'قبل النشر، يدقّق شخص كل معلومة مقابل مصدرها المرقّم، ويوافق المؤسس على الورقة.')
LBL['ar'].update({
    'Checked against the named sources by SI and approved under the Founder’s release checklist, {0}. Teacher feedback is welcome.':
        'دُقّقت مقابل المصادر المذكورة بأدوات الذكاء الاصطناعي، واعتُمدت وفق قائمة النشر التي وضعها المؤسس، {0}. نرحّب بملاحظات المعلمين.',
    'Reviewed by the Founder, {0}.': 'راجعها المؤسس، {0}.', 'Reviewed by the Founder.': 'راجعها المؤسس.',
    'Release check': 'تدقيق ما قبل النشر', 'Approved under the Founder’s release checklist.': 'معتمدة وفق قائمة النشر التي وضعها المؤسس.',
    'Founder review': 'مراجعة المؤسس', 'Founder': 'المؤسس', 'Date not recorded.': 'لم يُسجَّل التاريخ.',
    'Version 2.1. Later corrections were checked by SI.': 'الإصدار 2.1. دُقّقت التصحيحات اللاحقة بأدوات الذكاء الاصطناعي.',
})
# Dec 18, 2026: Italian editions (eduki). Left to right, like English; only the fixed labels change.
LBL['it'] = {
    'Source {0}': 'Fonte {0}', 'Name:': 'Nome:', 'Date:': 'Data:',
    'How this sheet was made and checked': 'Come è stata preparata e controllata questa scheda',
    'Written and structured by Saving Planets, with SI support for research and first drafts. Every fact is traced to a numbered source in Sources and further reading. ':
        'Scritta e strutturata da Saving Planets, con il supporto di strumenti di intelligenza artificiale per la ricerca e le prime bozze. Ogni fatto rimanda a una fonte numerata in «Fonti e letture di approfondimento». ',
    'Version {0}. Sources checked {1}. {2}': 'Versione {0}. Fonti controllate il {1}. {2}',
    'Last reviewed': 'Ultima revisione', 'Sources last checked {0}. {1}': 'Fonti controllate l\u2019ultima volta il {0}. {1}',
    'At a glance': 'In breve', 'Item': 'Voce', 'Details': 'Dettagli',
    'Big question and learning goals': 'Grande domanda e obiettivi di apprendimento', 'Big question:': 'Grande domanda:',
    'By the end of the lesson, students will be able to:': 'Alla fine della lezione, gli studenti sapranno:',
    'Success criteria, in student words:': 'Criteri di successo, con le parole degli studenti:',
    'Teacher background': 'Informazioni per l\u2019insegnante', 'Words to teach': 'Parole da insegnare',
    'Word': 'Parola', 'Student-friendly meaning': 'Significato per gli studenti', 'Source': 'Fonte',
    'Common mistakes and how to fix them': 'Errori comuni e come correggerli',
    'Skills students should already have:': 'Competenze che gli studenti dovrebbero già avere:',
    'Lesson plan: {0} minutes': 'Piano della lezione: {0} minuti',
    'Stage': 'Fase', 'Minutes': 'Minuti', 'What the teacher does': 'Che cosa fa l\u2019insegnante', 'What students do and what you see': 'Che cosa fanno gli studenti e che cosa osservate',
    'Before class': 'Prima della lezione', 'If you have less time': 'Se avete meno tempo',
    'Optional hands-on extension': 'Attività pratica facoltativa', 'Optional hands-on extension:': 'Attività pratica facoltativa:',
    'Support, challenge and access': 'Supporto, sfida e accessibilità', 'Need': 'Esigenza', 'What to offer': 'Che cosa offrire',
    'How to assess it': 'Come valutare',
    'How this helps save planets': 'Come questo aiuta a salvare i pianeti', 'For people:': 'Per le persone:', 'For nature:': 'Per la natura:',
    'How this lesson fits the standards': 'Come questa lezione si collega agli standard',
    'Standard': 'Standard', 'Official wording': 'Testo ufficiale (in inglese)', 'How well it fits': 'Grado di corrispondenza', 'What is and is not covered': 'Che cosa è coperto e che cosa no',
    'The three dimensions of NGSS learning': 'Le tre dimensioni dell\u2019apprendimento NGSS',
    'Sources and further reading': 'Fonti e letture di approfondimento',
    'Each source was opened and checked on {0}. Source numbers match the superscript numbers on this sheet: select a number to jump here, and the arrow beside a source to return to the text. ':
        'Ogni fonte è stata aperta e controllata il {0}. I numeri delle fonti corrispondono ai numeri in apice di questa scheda: selezionate un numero per arrivare qui, e la freccia accanto a una fonte per tornare al testo. ',
    'Back to where source {0} is cited': 'Torna al punto in cui è citata la fonte {0}', 'Back to the text': 'Torna al testo',
    '&ldquo;': '«', ',&rdquo;': '»,',
    'How this sheet is designed': 'Come è progettata questa scheda', 'License and credits': 'Licenza e crediti',
    'On savingplanets.com': 'Su savingplanets.com',
    'Curriculum review': 'Revisione didattica', 'Review log': 'Registro delle revisioni',
    'Step': 'Passaggio', 'Who': 'Chi', 'Notes': 'Note',
    'Draft and source check': 'Bozza e controllo delle fonti', 'SI tools': 'Strumenti di IA',
    'Figures traced to the numbered sources.': 'Cifre ricondotte alle fonti numerate.', ' Not yet checked by a person.': ' Non ancora controllate da una persona.',
    'Fact check by a person': 'Verifica dei fatti da parte di una persona', 'Founder approval': 'Approvazione del fondatore', 'Classroom trial': 'Prova in classe',
    'Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist)': 'Team didattico di Saving Planets (cofondatore; specialista di curricoli STEM)',
    'Classroom use and curriculum fit.': 'Uso in classe e coerenza con il curricolo.', 'Not yet trialed.': 'Non ancora provata.',
    'fact check': 'verifica dei fatti', 'curriculum review': 'revisione didattica',
    'Reviewed by a person: {0} completed {1}.': 'Rivista da una persona: {0} completata il {1}.',
    'Review by a person: pending.': 'Revisione da parte di una persona: in attesa.',
    'Reviewed by a person: {0}. In progress: {1}.': 'Rivista da una persona: {0}. In corso: {1}.',
    ', ': ', ', ' and ': ' e ', '; ': '; ',
    'Tried this in class? Tell us how it went, or what to fix, through the Teachers and Schools section of the Contact page. Corrections are credited.':
        'L\u2019avete provata in classe? Diteci com\u2019è andata, o che cosa correggere, tramite la sezione Insegnanti e scuole della pagina Contatti. Ogni correzione viene riconosciuta.',
    'Before release, the sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). They review and assist with curriculum buildout. They are not the authors of the science.':
        'Prima della pubblicazione, il team didattico di Saving Planets (cofondatore; specialista di curricoli STEM) rivede la scheda per l\u2019uso in classe e la coerenza con il curricolo. Rivede e aiuta a costruire il curricolo; non è l\u2019autore dei contenuti scientifici.',
    'Before release, every fact is checked by a person against its numbered source, and the sheet is approved by the Founder.':
        'Prima della pubblicazione, una persona controlla ogni fatto con la sua fonte numerata, e il fondatore approva la scheda.',
}
# Dec 18, 2026: Spanish editions (eduki Spain). Left to right; only the fixed labels change.
LBL['es'] = {
    'Source {0}': 'Fuente {0}', 'Name:': 'Nombre:', 'Date:': 'Fecha:',
    'How this sheet was made and checked': 'Cómo se elaboró y revisó esta ficha',
    'Written and structured by Saving Planets, with SI support for research and first drafts. Every fact is traced to a numbered source in Sources and further reading. ':
        'Redactada y estructurada por Saving Planets, con apoyo de herramientas de inteligencia artificial para la investigación y los primeros borradores. Cada dato remite a una fuente numerada en «Fuentes y lecturas complementarias». ',
    'Version {0}. Sources checked {1}. {2}': 'Versión {0}. Fuentes revisadas el {1}. {2}',
    'Last reviewed': 'Última revisión', 'Sources last checked {0}. {1}': 'Fuentes revisadas por última vez el {0}. {1}',
    'At a glance': 'De un vistazo', 'Item': 'Elemento', 'Details': 'Detalles',
    'Big question and learning goals': 'Gran pregunta y objetivos de aprendizaje', 'Big question:': 'Gran pregunta:',
    'By the end of the lesson, students will be able to:': 'Al final de la clase, el alumnado será capaz de:',
    'Success criteria, in student words:': 'Criterios de logro, con palabras del alumnado:',
    'Teacher background': 'Información para el docente', 'Words to teach': 'Vocabulario clave',
    'Word': 'Palabra', 'Student-friendly meaning': 'Significado para el alumnado', 'Source': 'Fuente',
    'Common mistakes and how to fix them': 'Errores frecuentes y cómo corregirlos',
    'Skills students should already have:': 'Destrezas que el alumnado debería tener ya:',
    'Lesson plan: {0} minutes': 'Plan de la clase: {0} minutos',
    'Stage': 'Fase', 'Minutes': 'Minutos', 'What the teacher does': 'Qué hace el docente', 'What students do and what you see': 'Qué hace el alumnado y qué observáis',
    'Before class': 'Antes de la clase', 'If you have less time': 'Si tenéis menos tiempo',
    'Optional hands-on extension': 'Actividad práctica opcional', 'Optional hands-on extension:': 'Actividad práctica opcional:',
    'Support, challenge and access': 'Apoyo, reto y accesibilidad', 'Need': 'Necesidad', 'What to offer': 'Qué ofrecer',
    'How to assess it': 'Cómo evaluar',
    'How this helps save planets': 'Cómo ayuda esto a salvar planetas', 'For people:': 'Para las personas:', 'For nature:': 'Para la naturaleza:',
    'How this lesson fits the standards': 'Cómo encaja esta clase en los estándares',
    'Standard': 'Estándar', 'Official wording': 'Texto oficial (en inglés)', 'How well it fits': 'Grado de ajuste', 'What is and is not covered': 'Qué se cubre y qué no',
    'The three dimensions of NGSS learning': 'Las tres dimensiones del aprendizaje NGSS',
    'Sources and further reading': 'Fuentes y lecturas complementarias',
    'Each source was opened and checked on {0}. Source numbers match the superscript numbers on this sheet: select a number to jump here, and the arrow beside a source to return to the text. ':
        'Cada fuente se abrió y se revisó el {0}. Los números de las fuentes coinciden con los números en superíndice de esta ficha: seleccionad un número para llegar aquí, y la flecha junto a una fuente para volver al texto. ',
    'Back to where source {0} is cited': 'Volver al lugar donde se cita la fuente {0}', 'Back to the text': 'Volver al texto',
    '&ldquo;': '«', ',&rdquo;': '»,',
    'How this sheet is designed': 'Cómo está diseñada esta ficha', 'License and credits': 'Licencia y créditos',
    'On savingplanets.com': 'En savingplanets.com',
    'Curriculum review': 'Revisión curricular', 'Review log': 'Registro de revisiones',
    'Step': 'Paso', 'Who': 'Quién', 'Notes': 'Notas',
    'Draft and source check': 'Borrador y revisión de fuentes', 'SI tools': 'Herramientas de IA',
    'Figures traced to the numbered sources.': 'Cifras remitidas a las fuentes numeradas.', ' Not yet checked by a person.': ' Aún no revisadas por una persona.',
    'Fact check by a person': 'Verificación de datos por una persona', 'Founder approval': 'Aprobación del fundador', 'Classroom trial': 'Prueba en el aula',
    'Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist)': 'Equipo curricular de Saving Planets (cofundador; especialista en currículo STEM)',
    'Classroom use and curriculum fit.': 'Uso en el aula y ajuste al currículo.', 'Not yet trialed.': 'Aún no probada.',
    'fact check': 'verificación de datos', 'curriculum review': 'revisión curricular',
    'Reviewed by a person: {0} completed {1}.': 'Revisada por una persona: {0} completada el {1}.',
    'Review by a person: pending.': 'Revisión por una persona: pendiente.',
    'Reviewed by a person: {0}. In progress: {1}.': 'Revisada por una persona: {0}. En curso: {1}.',
    ', ': ', ', ' and ': ' y ', '; ': '; ',
    'Tried this in class? Tell us how it went, or what to fix, through the Teachers and Schools section of the Contact page. Corrections are credited.':
        '¿La habéis probado en clase? Contadnos cómo fue, o qué corregir, en la sección Docentes y centros de la página de Contacto. Cada corrección se reconoce.',
    'Before release, the sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). They review and assist with curriculum buildout. They are not the authors of the science.':
        'Antes de publicarla, el equipo curricular de Saving Planets (cofundador; especialista en currículo STEM) revisa la ficha para su uso en el aula y su ajuste al currículo. Revisa y ayuda a construir el currículo; no es autor de los contenidos científicos.',
    'Before release, every fact is checked by a person against its numbered source, and the sheet is approved by the Founder.':
        'Antes de publicarla, una persona comprueba cada dato con su fuente numerada y el fundador aprueba la ficha.',
}
# Dec 31, 2026: the Dec 29 review wording (checked by SI, approved under the Founder's release checklist) in Spanish and Italian
LBL['es'].update({
    'Checked against the named sources by SI and approved under the Founder’s release checklist, {0}. Teacher feedback is welcome.':
        'Comprobada con las fuentes citadas mediante herramientas de IA y aprobada según la lista de verificación del fundador para la publicación, {0}. Agradecemos los comentarios del profesorado.',
    'Reviewed by the Founder, {0}.': 'Revisada por el fundador, {0}.', 'Reviewed by the Founder.': 'Revisada por el fundador.',
    'Release check': 'Control previo a la publicación', 'Approved under the Founder’s release checklist.': 'Aprobada según la lista de verificación del fundador para la publicación.',
    'Founder review': 'Revisión del fundador', 'Founder': 'Fundador', 'Date not recorded.': 'Fecha no registrada.',
    'Version 2.1. Later corrections were checked by SI.': 'Versión 2.1. Las correcciones posteriores se comprobaron con herramientas de IA.',
    'Version 2.0 (pilot draft). Later corrections were checked by SI.': 'Versión 2.0 (borrador piloto). Las correcciones posteriores se comprobaron con herramientas de IA.',
})
LBL['it'].update({
    'Checked against the named sources by SI and approved under the Founder’s release checklist, {0}. Teacher feedback is welcome.':
        'Controllata sulle fonti citate con strumenti di IA e approvata secondo la lista di controllo del fondatore per la pubblicazione, {0}. I commenti degli insegnanti sono benvenuti.',
    'Reviewed by the Founder, {0}.': 'Rivista dal fondatore, {0}.', 'Reviewed by the Founder.': 'Rivista dal fondatore.',
    'Release check': 'Controllo prima della pubblicazione', 'Approved under the Founder’s release checklist.': 'Approvata secondo la lista di controllo del fondatore per la pubblicazione.',
    'Founder review': 'Revisione del fondatore', 'Founder': 'Fondatore', 'Date not recorded.': 'Data non registrata.',
    'Version 2.1. Later corrections were checked by SI.': 'Versione 2.1. Le correzioni successive sono state controllate con strumenti di IA.',
    'Version 2.0 (pilot draft). Later corrections were checked by SI.': 'Versione 2.0 (bozza pilota). Le correzioni successive sono state controllate con strumenti di IA.',
})
# Jan 1, 2027: French and Hebrew fixed labels, matching the Spanish and Italian sets.
LBL['fr'] = {
    'Source {0}': 'Source {0}', 'Name:': 'Nom :', 'Date:': 'Date :',
    'How this sheet was made and checked': 'Comment cette fiche a été préparée et vérifiée',
    'Written and structured by Saving Planets, with SI support for research and first drafts. Every fact is traced to a numbered source in Sources and further reading. ':
        'Rédigée et structurée par Saving Planets, avec l’aide d’outils d’intelligence artificielle pour la recherche et les premières versions. Chaque fait renvoie à une source numérotée dans « Sources et lectures complémentaires ». ',
    'Version {0}. Sources checked {1}. {2}': 'Version {0}. Sources vérifiées le {1}. {2}',
    'Last reviewed': 'Dernière relecture', 'Sources last checked {0}. {1}': 'Sources vérifiées pour la dernière fois le {0}. {1}',
    'At a glance': 'En un coup d’œil', 'Item': 'Élément', 'Details': 'Détails',
    'Big question and learning goals': 'Grande question et objectifs d’apprentissage', 'Big question:': 'Grande question :',
    'By the end of the lesson, students will be able to:': 'À la fin de la leçon, les élèves seront capables de :',
    'Success criteria, in student words:': 'Critères de réussite, avec les mots des élèves :',
    'Teacher background': 'Informations pour l’enseignant', 'Words to teach': 'Mots à enseigner',
    'Word': 'Mot', 'Student-friendly meaning': 'Sens pour les élèves', 'Source': 'Source',
    'Common mistakes and how to fix them': 'Erreurs fréquentes et comment les corriger',
    'Skills students should already have:': 'Compétences que les élèves devraient déjà avoir :',
    'Lesson plan: {0} minutes': 'Plan de la leçon : {0} minutes',
    'Stage': 'Étape', 'Minutes': 'Minutes', 'What the teacher does': 'Ce que fait l’enseignant', 'What students do and what you see': 'Ce que font les élèves et ce que vous observez',
    'Before class': 'Avant le cours', 'If you have less time': 'Si vous avez moins de temps',
    'Optional hands-on extension': 'Prolongement pratique facultatif', 'Optional hands-on extension:': 'Prolongement pratique facultatif :',
    'Support, challenge and access': 'Soutien, défi et accessibilité', 'Need': 'Besoin', 'What to offer': 'Ce que l’on peut proposer',
    'How to assess it': 'Comment l’évaluer',
    'How this helps save planets': 'Comment cette leçon aide à protéger les planètes', 'For people:': 'Pour les personnes :', 'For nature:': 'Pour la nature :',
    'How this lesson fits the standards': 'Comment cette leçon correspond aux standards',
    'Standard': 'Standard', 'Official wording': 'Texte officiel (en anglais)', 'How well it fits': 'Degré de correspondance', 'What is and is not covered': 'Ce qui est couvert et ce qui ne l’est pas',
    'The three dimensions of NGSS learning': 'Les trois dimensions de l’apprentissage NGSS',
    'Sources and further reading': 'Sources et lectures complémentaires',
    'Each source was opened and checked on {0}. Source numbers match the superscript numbers on this sheet: select a number to jump here, and the arrow beside a source to return to the text. ':
        'Chaque source a été ouverte et vérifiée le {0}. Les numéros des sources correspondent aux numéros en exposant de cette fiche : sélectionnez un numéro pour arriver ici, et la flèche à côté d’une source pour revenir au texte. ',
    'Back to where source {0} is cited': 'Retour à l’endroit où la source {0} est citée', 'Back to the text': 'Retour au texte',
    '&ldquo;': '« ', ',&rdquo;': ' »,',
    'How this sheet is designed': 'Comment cette fiche est conçue', 'License and credits': 'Licence et crédits',
    'On savingplanets.com': 'Sur savingplanets.com',
    'Curriculum review': 'Relecture du programme', 'Review log': 'Journal des relectures',
    'Step': 'Étape', 'Who': 'Qui', 'Notes': 'Notes',
    'Draft and source check': 'Version de travail et vérification des sources', 'SI tools': 'Outils d’IA',
    'Figures traced to the numbered sources.': 'Chiffres reliés aux sources numérotées.', ' Not yet checked by a person.': ' Pas encore vérifiés par une personne.',
    'Fact check by a person': 'Vérification des faits par une personne', 'Founder approval': 'Approbation du fondateur', 'Classroom trial': 'Essai en classe',
    'Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist)': 'Équipe pédagogique de Saving Planets (cofondateur ; spécialiste des programmes STEM)',
    'Classroom use and curriculum fit.': 'Usage en classe et adéquation au programme.', 'Not yet trialed.': 'Pas encore essayée.',
    'fact check': 'vérification des faits', 'curriculum review': 'relecture du programme',
    'Reviewed by a person: {0} completed {1}.': 'Relue par une personne : {0} terminée le {1}.',
    'Review by a person: pending.': 'Relecture par une personne : en attente.',
    'Reviewed by a person: {0}. In progress: {1}.': 'Relue par une personne : {0}. En cours : {1}.',
    ', ': ', ', ' and ': ' et ', '; ': ' ; ',
    'Tried this in class? Tell us how it went, or what to fix, through the Teachers and Schools section of the Contact page. Corrections are credited.':
        'Vous l’avez essayée en classe ? Dites-nous comment cela s’est passé, ou ce qu’il faut corriger, dans la section Enseignants et écoles de la page Contact. Chaque correction est créditée.',
    'Before release, the sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). They review and assist with curriculum buildout. They are not the authors of the science.':
        'Avant publication, l’équipe pédagogique de Saving Planets (cofondateur ; spécialiste des programmes STEM) relit la fiche pour l’usage en classe et l’adéquation au programme. Elle relit et aide à construire le programme ; elle n’est pas l’auteur des contenus scientifiques.',
    'Before release, every fact is checked by a person against its numbered source, and the sheet is approved by the Founder.':
        'Avant publication, une personne vérifie chaque fait avec sa source numérotée, et le fondateur approuve la fiche.',
    'Checked against the named sources by SI and approved under the Founder’s release checklist, {0}. Teacher feedback is welcome.':
        'Vérifiée par rapport aux sources citées avec des outils d’IA et approuvée selon la liste de contrôle du fondateur pour la publication, {0}. Les commentaires des enseignants sont les bienvenus.',
    'Reviewed by the Founder, {0}.': 'Relue par le fondateur, {0}.', 'Reviewed by the Founder.': 'Relue par le fondateur.',
    'Release check': 'Contrôle avant publication', 'Approved under the Founder’s release checklist.': 'Approuvée selon la liste de contrôle du fondateur pour la publication.',
    'Founder review': 'Relecture du fondateur', 'Founder': 'Fondateur', 'Date not recorded.': 'Date non enregistrée.',
    'Version 2.1. Later corrections were checked by SI.': 'Version 2.1. Les corrections ultérieures ont été vérifiées avec des outils d’IA.',
    'Version 2.0 (pilot draft). Later corrections were checked by SI.': 'Version 2.0 (version pilote). Les corrections ultérieures ont été vérifiées avec des outils d’IA.',
}
LBL['he'] = {
    'Source {0}': 'מקור {0}', 'Name:': 'שם:', 'Date:': 'תאריך:',
    'How this sheet was made and checked': 'איך הדף הוכן ונבדק',
    'Written and structured by Saving Planets, with SI support for research and first drafts. Every fact is traced to a numbered source in Sources and further reading. ':
        'נכתב ונערך בידי Saving Planets, בסיוע כלי בינה מלאכותית למחקר ולטיוטות ראשונות. כל עובדה מפנה למקור ממוספר בסעיף «מקורות וקריאה נוספת». ',
    'Version {0}. Sources checked {1}. {2}': 'גרסה {0}. המקורות נבדקו ב־{1}. {2}',
    'Last reviewed': 'נבדק לאחרונה', 'Sources last checked {0}. {1}': 'המקורות נבדקו לאחרונה ב־{0}. {1}',
    'At a glance': 'במבט אחד', 'Item': 'פריט', 'Details': 'פרטים',
    'Big question and learning goals': 'השאלה הגדולה ומטרות הלמידה', 'Big question:': 'השאלה הגדולה:',
    'By the end of the lesson, students will be able to:': 'בסוף השיעור התלמידים יוכלו:',
    'Success criteria, in student words:': 'קריטריוני הצלחה, במילים של התלמידים:',
    'Teacher background': 'רקע למורה', 'Words to teach': 'מילים ללמד',
    'Word': 'מילה', 'Student-friendly meaning': 'משמעות בשפה של התלמידים', 'Source': 'מקור',
    'Common mistakes and how to fix them': 'טעויות נפוצות ואיך לתקן אותן',
    'Skills students should already have:': 'מיומנויות שכבר אמורות להיות לתלמידים:',
    'Lesson plan: {0} minutes': 'מערך השיעור: {0} דקות',
    'Stage': 'שלב', 'Minutes': 'דקות', 'What the teacher does': 'מה המורה עושה', 'What students do and what you see': 'מה התלמידים עושים ומה רואים',
    'Before class': 'לפני השיעור', 'If you have less time': 'אם יש פחות זמן',
    'Optional hands-on extension': 'הרחבה מעשית רשות', 'Optional hands-on extension:': 'הרחבה מעשית רשות:',
    'Support, challenge and access': 'תמיכה, אתגר ונגישות', 'Need': 'צורך', 'What to offer': 'מה להציע',
    'How to assess it': 'איך להעריך',
    'How this helps save planets': 'איך השיעור עוזר לשמור על כוכבי הלכת', 'For people:': 'לאנשים:', 'For nature:': 'לטבע:',
    'How this lesson fits the standards': 'איך השיעור מתאים לתקנים',
    'Standard': 'תקן', 'Official wording': 'נוסח רשמי (באנגלית)', 'How well it fits': 'מידת ההתאמה', 'What is and is not covered': 'מה מכוסה ומה לא',
    'The three dimensions of NGSS learning': 'שלושת ממדי הלמידה של NGSS',
    'Sources and further reading': 'מקורות וקריאה נוספת',
    'Each source was opened and checked on {0}. Source numbers match the superscript numbers on this sheet: select a number to jump here, and the arrow beside a source to return to the text. ':
        'כל מקור נפתח ונבדק ב־{0}. מספרי המקורות תואמים למספרים העיליים בדף: בחרו מספר כדי להגיע לכאן, ואת החץ ליד מקור כדי לחזור לטקסט. ',
    'Back to where source {0} is cited': 'חזרה למקום שבו מצוטט מקור {0}', 'Back to the text': 'חזרה לטקסט',
    '&ldquo;': '״', ',&rdquo;': '״,',
    'How this sheet is designed': 'איך הדף בנוי', 'License and credits': 'רישיון וקרדיטים',
    'On savingplanets.com': 'באתר savingplanets.com',
    'Curriculum review': 'בדיקת תוכנית הלימודים', 'Review log': 'יומן הבדיקות',
    'Step': 'שלב', 'Who': 'מי', 'Notes': 'הערות',
    'Draft and source check': 'טיוטה ובדיקת מקורות', 'SI tools': 'כלי בינה מלאכותית',
    'Figures traced to the numbered sources.': 'המספרים מקושרים למקורות הממוספרים.', ' Not yet checked by a person.': ' עדיין לא נבדקו בידי אדם.',
    'Fact check by a person': 'בדיקת עובדות בידי אדם', 'Founder approval': 'אישור המייסד', 'Classroom trial': 'ניסוי בכיתה',
    'Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist)': 'צוות תוכנית הלימודים של Saving Planets (מייסד שותף; מומחה לתוכנית STEM)',
    'Classroom use and curriculum fit.': 'שימוש בכיתה והתאמה לתוכנית הלימודים.', 'Not yet trialed.': 'עדיין לא נוסה.',
    'fact check': 'בדיקת עובדות', 'curriculum review': 'בדיקת תוכנית הלימודים',
    'Reviewed by a person: {0} completed {1}.': 'נבדק בידי אדם: {0} הושלם ב־{1}.',
    'Review by a person: pending.': 'בדיקה בידי אדם: ממתינה.',
    'Reviewed by a person: {0}. In progress: {1}.': 'נבדק בידי אדם: {0}. בתהליך: {1}.',
    ', ': ', ', ' and ': ' ו', '; ': '; ',
    'Tried this in class? Tell us how it went, or what to fix, through the Teachers and Schools section of the Contact page. Corrections are credited.':
        'ניסיתם את השיעור בכיתה? ספרו לנו איך היה, או מה לתקן, דרך מדור המורים ובתי הספר בדף יצירת הקשר. כל תיקון מקבל קרדיט.',
    'Before release, the sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). They review and assist with curriculum buildout. They are not the authors of the science.':
        'לפני הפרסום, צוות תוכנית הלימודים של Saving Planets (מייסד שותף; מומחה לתוכנית STEM) בודק את הדף לשימוש בכיתה ולהתאמה לתוכנית. הצוות בודק ומסייע בבניית התוכנית; הוא אינו מחבר התוכן המדעי.',
    'Before release, every fact is checked by a person against its numbered source, and the sheet is approved by the Founder.':
        'לפני הפרסום, אדם בודק כל עובדה מול המקור הממוספר שלה, והמייסד מאשר את הדף.',
    'Checked against the named sources by SI and approved under the Founder’s release checklist, {0}. Teacher feedback is welcome.':
        'נבדק מול המקורות שצוינו בכלי בינה מלאכותית ואושר לפי רשימת הבדיקה של המייסד לפרסום, {0}. נשמח למשוב ממורים.',
    'Reviewed by the Founder, {0}.': 'נבדק בידי המייסד, {0}.', 'Reviewed by the Founder.': 'נבדק בידי המייסד.',
    'Release check': 'בדיקה לפני פרסום', 'Approved under the Founder’s release checklist.': 'אושר לפי רשימת הבדיקה של המייסד לפרסום.',
    'Founder review': 'בדיקת המייסד', 'Founder': 'המייסד', 'Date not recorded.': 'התאריך לא נרשם.',
    'Version 2.1. Later corrections were checked by SI.': 'גרסה 2.1. תיקונים מאוחרים יותר נבדקו בכלי בינה מלאכותית.',
    'Version 2.0 (pilot draft). Later corrections were checked by SI.': 'גרסה 2.0 (טיוטת פיילוט). תיקונים מאוחרים יותר נבדקו בכלי בינה מלאכותית.',
}
def url_vis(u):
    """Line-break hints after "/" and "-" in a URL, but not inside "://" or after its last character."""
    return re.sub(r'(?<!:)(?<!:/)([/-])(?!/)(?=.)', r'\1<wbr>', u)
def url_rtl(u, href=None):
    """Dec 16, 2026 (Chief of Staff review of #772): in a right-to-left sheet a URL goes on its own line, as one left-to-right
    run that wraps only after "/" or "-" and never mixes with the Arabic around it."""
    vis = url_vis(E(u))
    return f'<br><span class="ts-url" dir="ltr"><a href="{E(href or u)}" target="_blank" rel="noopener">{vis}</a></span>'
# Dec 31, 2026: Spanish and Italian labels and A4 apply only to a sheet whose JSON says "localized_edition": true. The other Spanish and Italian
# sheets keep the output they have on main until each one is rebuilt and its layout is checked.
_LOCAL = [True]
def localized(d): return d.get('lang') not in ('es', 'it') or bool(d.get('localized_edition'))
def tl(s):
    return LBL.get(_LANG[0], {}).get(s, s) if _LOCAL[0] else s
_LTR = re.compile(r"(?<![\w\[&#;/.\-])([A-Za-z0-9][A-Za-z0-9 .,:/×÷=+\-−–_%°²³⁻¹·~≈≤≥()|^]*[A-Za-z0-9%°²³¹)/])|(?<![\w\[&#;])([A-Za-z0-9])(?![\w])")
def ltr(t):
    """In a right-to-left sheet, isolate already-escaped Latin, number, formula and URL runs as left-to-right."""
    if _LANG[0] not in RTL: return t
    def wrap(m):
        x = m.group(0); tail = ''
        while x.endswith(')') and x.count(')') > x.count('('): x, tail = x[:-1], ')' + tail   # a closing bracket of the Arabic sentence stays outside
        x = x.rstrip(' .,:'); rest = m.group(0)[len(x):len(m.group(0)) - len(tail)] + tail
        mu = re.search(r'(?:https?://)?[A-Za-z0-9.-]+\.[a-z]{2,}/\S*', x) if x else None
        if mu:   # a web address in a sentence goes on a line of its own; any words before it stay in the sentence
            pre = x[:mu.start()].rstrip()
            return ((f'<bdi dir="ltr">{pre}</bdi> ' if pre else '') + '<br><span class="ts-url" dir="ltr">' + url_vis(mu.group(0)) + '</span><br>' + rest.lstrip())
        return f'<bdi dir="ltr">{x}</bdi>{rest}' if x else m.group(0)
    return _LTR.sub(wrap, t)
def _cite_links(group, sep):
    out = []
    for n in re.findall(r'\d+', group):
        k = _SEEN[n] = _SEEN.get(n, 0) + 1
        out.append(f'<a class="ts-ref" id="ts-r{n}-{k}" href="#ts-src-{n}" aria-label="{tl('Source {0}').format(n)}">{n}</a>')
    return sep.join(out)
def refs(s):
    """Bracketed source numbers [n] become superscript links down to the numbered entry in Sources (Dec 6, 2026).
    A cell that holds only source numbers shows them as plain linked numbers."""
    t = ltr(E(s))
    if re.fullmatch(r'\s*(?:\[\d+\])+\s*', t):
        return '<span class="ts-cite-cell">' + _cite_links(t, ', ') + '</span>'
    return _CITE.sub(lambda m: '<sup class="ts-cite">' + _cite_links(m.group(1), '<span class="ts-comma">,</span>') + '</sup>', t)
def table(head, rows, cls='ts-table', caption=None):
    o = [f'<div class="ts-table-wrap"><table class="{cls}">']
    if caption: o.append(f'<caption>{refs(caption)}</caption>')
    o.append('<thead><tr>' + ''.join(f'<th scope="col">{ltr(E(h))}</th>' for h in head) + '</tr></thead><tbody>')
    for r in rows:
        o.append('<tr>' + f'<th scope="row">{refs(r[0])}</th>' + ''.join(f'<td data-label="{E(head[i + 1]) if i + 1 < len(head) else ""}">{refs(c)}</td>' for i, c in enumerate(r[1:])) + '</tr>')
    o.append('</tbody></table></div>')
    return ''.join(o)
def ul(items, tag='ul', cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c}>' + ''.join(f'<li>{refs(i)}</li>' for i in items) + f'</{tag}>'

def fig(src, alt, w=None, img_base=''):
    """Figure with real alt text. src is relative to the site root; img_base is '' on the site and a file:// base for the PDF build."""
    wid = f' style="max-width:{int(w)}%"' if w else ''
    return f'<figure class="ts-fig"><img src="{E(img_base + src)}" alt="{E(alt)}" loading="lazy"{wid}></figure>'
def blocks(items, img_base=''):
    """Ordered content blocks for student pages and answer keys. Each item is a one-key dict:
    h (h4 heading), h3 (h3 heading), p (paragraph), ol, ul (lists), table ({head, rows, cls}), fig ({src, alt, w}),
    namedate (Name and Date line), writing (blank lines to write on, n)."""
    o = []
    for it in items:
        (k, v), = it.items()
        if k == 'h': o.append(f'<h4>{refs(v)}</h4>')
        elif k == 'h3': o.append(f'<h3>{refs(v)}</h3>')
        elif k == 'p': o.append(f'<p>{refs(v)}</p>')
        elif k == 'ol': o.append(ul(v, 'ol', 'ts-questions'))
        elif k == 'ul': o.append(ul(v))
        elif k == 'table': o.append(table(v['head'], v['rows'], v.get('cls', 'ts-table'), v.get('caption')))
        elif k == 'fig': o.append(fig(v['src'], v['alt'], v.get('w'), img_base))
        elif k == 'namedate': o.append(f'<p class="ts-namedate">{tl("Name:")} ______________________________ &nbsp; {tl("Date:")} ______________</p>')
        elif k == 'writing': o.append('<div class="ts-lines" aria-hidden="true">' + '<p>&nbsp;</p>' * int(v) + '</div>')
        else: raise ValueError('unknown block ' + k)
    return ''.join(o)

# Standing labels and print rule (Dec 6, 2026): the Answer Key is a clear heading and starts a new printed page.
# Translations are used when a sheet is built in that language; English pages stay in English.
ANSWER_KEY_LABEL = {
    'en': 'Answer Key',
    'es': 'Clave de respuestas',
    'fr': 'Corrigé',
    'it': 'Chiave delle risposte',
    'he': 'מפתח תשובות',
    'ar': 'مفتاح الإجابات',
}
TS_FIG_CSS = (
    '<style>\n'
    '.ts-fig, .ts-card { margin: .6rem 0; }\n'
    '.ts-fig img, .ts-card img { max-width: 100%; height: auto; }\n'
    '.ts-card img { max-width: min(100%, 34rem); }\n'
    '.ts-credit { font-size: .85em; }\n'
    '.ts-write td { height: 3.4rem; }\n'
    '@media print {\n'
    '  .ts-student, .ts-cards { break-before: page; page-break-before: always; }\n'
    '  .ts-fig, .ts-card, .ts-student table, .ts-student li { break-inside: avoid; page-break-inside: avoid; }\n'
    '}\n'
    '</style>'
)
TS_PRINT_CSS = (
    '<style>\n'
    '@media print {\n'
    '  html, html.dark { background: #fff !important; color-scheme: light !important; }\n'
    '  html body, html body.pranjay, html body.pranjay.toc-sub[class], html body main, .sp-hub.teacher-box { background: #fff !important; }\n'
    '  .ts-key { break-before: page; page-break-before: always; }\n'
    '  .ts-key > h3 { break-after: avoid; page-break-after: avoid; }\n'
    '}\n'
    '</style>'
)
def sheet_lang(page='', d=None):
    if d and d.get('lang') in ANSWER_KEY_LABEL:
        return d['lang']
    top = page.replace('\\', '/').split('/')[0] if page else ''
    if top in ANSWER_KEY_LABEL:
        return top
    return 'en'
def answer_key_label(page='', d=None):
    if d and d.get('answer_key_label'):
        return d['answer_key_label']
    return ANSWER_KEY_LABEL[sheet_lang(page, d)]

# Dec 13, 2026: the review log is filled from data["review"], copied from the signed rows of the review sign-off log.
# Keys: fact_check, curriculum, founder, trial; each {"who": role, "date": "Month D, YYYY", "notes": optional}.
# A step with no entry stays blank. Never fill a step that has not been signed off.
REVIEW_STEPS = [('fact_check', 'Fact check by a person', '', ''),
                ('curriculum', 'Curriculum review', 'Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist)', 'Classroom use and curriculum fit.'),
                ('founder', 'Founder approval', '', ''),
                ('trial', 'Classroom trial', '', 'Not yet trialed.')]
REQUIRED_REVIEW = ('fact_check', 'curriculum', 'founder')  # default; a sheet's data may set "review_required"
def required(d): return tuple(d.get('review_required') or REQUIRED_REVIEW)
def curriculum_review(d): return 'curriculum' in required(d)
REVIEW_TEXT_STAFF = ('Before release, the sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). '
                     'They review and assist with curriculum buildout. They are not the authors of the science.')
REVIEW_TEXT_FOUNDER = 'Before release, every fact is checked by a person against its numbered source, and the sheet is approved by the Founder.'
def review_text(d):
    if candidate_edition(d): return ''
    return '' if by_rule(d) else tl(REVIEW_TEXT_STAFF if curriculum_review(d) else REVIEW_TEXT_FOUNDER)
REVIEW_NAMES = {'fact_check': 'fact check', 'curriculum': 'curriculum review', 'founder': 'Founder approval'}
# Dec 29, 2026 (Bryan): a sheet released under the Tes-checklist rule was checked by SI, so it must never say "Reviewed by a
# person". A real founder read-through goes in review["founder_review"]: {"who": "Founder", "date": optional, "notes": optional}.
def by_rule(d):
    r = d.get('review') or {}
    return any('checklist rule' in ((r.get(k) or {}).get('who') or '') for k in REQUIRED_REVIEW)
def local_date(s):
    m = re.fullmatch(r'December (\d{1,2}), (\d{4})', s or '')
    form = {'ar': '{0} ديسمبر {1}', 'es': '{0} de diciembre de {1}', 'it': '{0} dicembre {1}', 'fr': '{0} décembre {1}', 'he': '{0} בדצמבר {1}'}.get(_LANG[0]) if _LOCAL[0] else None
    return form.format(m.group(1), m.group(2)) if m and form else (s or '')
def rule_status(d):
    r = d['review']; f = r.get('founder_review')
    out = tl('Checked against the named sources by SI and approved under the Founder’s release checklist, {0}. Teacher feedback is welcome.').format(local_date(r['founder']['date']))
    if f:
        out = (tl('Reviewed by the Founder, {0}.').format(local_date(f['date'])) if f.get('date') else tl('Reviewed by the Founder.')) + ' ' + out
    return out
def candidate_edition(d):
    return bool(d.get('candidate_status'))
def candidate_status_text(d):
    cs = d.get('candidate_status') or {}
    if cs.get('display'):
        return cs['display']
    versions = ', '.join(f"Version {h.get('version')}" for h in (d.get('review_history') or []) if h.get('version'))
    extra = f" Earlier approval is kept only as history for {versions}." if versions else ''
    return f"Candidate under review. Not cleared or released.{extra}"
def candidate_rows(d):
    rows = [[tl('Draft and source check'), tl('SI tools'), d['sources_checked'], tl('Figures traced to the numbered sources.')],
            [tl('Current edition'), '', '', tl('Candidate under review. Not cleared or released.')]]
    for h in d.get('review_history') or []:
        rows.append([f"Version {h.get('version', '')} history", h.get('who', ''), local_date(h.get('date', '')), h.get('notes', '')])
    return rows + [[tl('Classroom trial'), '', '', tl('Not yet trialed.')]]
def review_status(d):
    if candidate_edition(d): return candidate_status_text(d)
    if by_rule(d): return rule_status(d)
    r = d.get('review') or {}
    req = required(d)
    done = [k for k in req if (r.get(k) or {}).get('date')]
    if len(done) == len(req):
        names = [tl(REVIEW_NAMES[k]) for k in req]
        names = tl(', ').join(names[:-1]) + tl(' and ') + names[-1] if len(names) > 1 else names[0]
        return tl('Reviewed by a person: {0} completed {1}.').format(names, r['founder']['date'])
    if not done:
        return tl('Review by a person: pending.')
    left = [tl(REVIEW_NAMES[k]) for k in req if k not in done]
    parts = tl('; ').join(f"{tl(REVIEW_NAMES[k])} {r[k]['date']}" for k in done)
    return tl('Reviewed by a person: {0}. In progress: {1}.').format(parts, tl(' and ').join(left))
def rule_rows(d):
    r = d['review']; f = r.get('founder_review')
    rows = [[tl('Draft and source check'), tl('SI tools'), d['sources_checked'], tl('Figures traced to the numbered sources.')],
            [tl('Release check'), tl('SI tools'), local_date(r['founder']['date']), tl('Approved under the Founder’s release checklist.')]]
    if f: rows.append([tl('Founder review'), tl(f['who']), local_date(f.get('date')), tl(f.get('notes', ''))])
    return rows + [[tl('Classroom trial'), '', '', tl('Not yet trialed.')]]
def review_rows(d):
    if candidate_edition(d): return candidate_rows(d)
    if by_rule(d): return rule_rows(d)
    r = d.get('review') or {}
    checked = bool(r.get('fact_check', {}).get('date'))
    rows = [[tl('Draft and source check'), tl('SI tools'), d['sources_checked'],
             tl('Figures traced to the numbered sources.') + ('' if checked else tl(' Not yet checked by a person.'))]]
    for k, step, who, notes in REVIEW_STEPS:
        e = r.get(k) or {}
        rows.append([tl(step), e.get('who') or tl(who), e.get('date', ''), e.get('notes') or tl(notes)])
    return rows

def render(d, head_html, actions_html, standards_html, pdf_href=None, base='', page='', img_base='', pdf_mode=False, variant='web'):
    _SEEN.clear()
    _LANG[0] = sheet_lang(page, d); _LOCAL[0] = localized(d)
    o = [head_html]
    if not pdf_mode: o.append(f'<p class="ts-kicker">Teacher sheet</p><p class="ts-title"><strong>{E(d["title"])}</strong></p>')
    o.append(f'<p class="ts-lead">{refs(d["lead"])}</p>')
    o.append(actions_html)
    if pdf_href:
        o.append(f'<p class="ts-download"><a href="{E(pdf_href)}" download>Download the teacher sheet (PDF): {E(d["title"])}</a></p>')
    o.append('<div class="ts-made" role="note"><h3>' + tl('How this sheet was made and checked') + '</h3>'
             '<p>' + tl('Written and structured by Saving Planets, with SI support for research and first drafts. Every fact is traced to a numbered source in Sources and further reading. ')
             + review_text(d) + '</p>'
             '<p class="ts-meta">' + tl('Version {0}. Sources checked {1}. {2}').format(ltr(E(d["version"])), ltr(E(d["sources_checked"])), ltr(E(review_status(d)))) + '</p></div>')
    glance = [[k, (tl('Sources last checked {0}. {1}').format(d['sources_checked'], review_status(d)) if k in ('Last reviewed', tl('Last reviewed')) else v)] for k, v in d['glance']]
    o.append('<h3>' + tl('At a glance') + '</h3>' + table([tl('Item'), tl('Details')], glance, 'ts-table ts-glance'))
    o.append('<h3>' + tl('Big question and learning goals') + '</h3>')
    o.append(f'<p class="ts-bigq"><strong>{tl("Big question:")}</strong> {refs(d["big_question"])}</p>')
    o.append('<p>' + tl('By the end of the lesson, students will be able to:') + '</p>' + ul(d['goals'], 'ol'))
    o.append('<p>' + tl('Success criteria, in student words:') + '</p>' + ul(d['success']))
    o.append('<h3>' + tl('Teacher background') + '</h3>')
    for h, p in d['background']:
        o.append(f'<h4>{ltr(E(h))}</h4>' + (ul(p) if isinstance(p, list) else f'<p>{refs(p)}</p>'))
    o.append('<h4>' + tl('Words to teach') + '</h4>' + table([tl('Word'), tl('Student-friendly meaning'), tl('Source')], d['words']))
    o.append('<h4>' + tl('Common mistakes and how to fix them') + '</h4>' + ul(d['mistakes']))
    o.append(f'<p class="ts-prereq"><strong>{tl("Skills students should already have:")}</strong> {refs(d["prereq"])}</p>')
    o.append('<h3>' + tl('Lesson plan: {0} minutes').format(ltr(str(d["plan_minutes"]))) + '</h3>')
    o.append(table([tl('Stage'), tl('Minutes'), tl('What the teacher does'), tl('What students do and what you see')], d['plan'], 'ts-table ts-plan'))
    o.append('<h4>' + tl('Before class') + '</h4>' + ul(d['prep']))
    o.append(f'<h4>{tl("If you have less time")}</h4><p>{refs(d["short"])}</p>')
    x = d.get('extension')
    if x:  # Rule E21 (Dec 16, 2026): optional hands-on extension, in the teacher notes and on its own line in Sources
        o.append(f'<h4 class="ts-ext-h">{tl("Optional hands-on extension")}</h4><p class="ts-ext">{refs(x["notes"])} ' + (url_rtl(x["url"]) if _LANG[0] in RTL else f'<bdi dir="ltr"><a href="{E(x["url"])}">{E(x["url"])}</a></bdi>') + '</p>')
    if d.get('student_pages'):
        o.append(TS_FIG_CSS)
        # Approved-template layout: separate student pages, image cards, support, rubric, then the Answer Key on a new page.
        for sp in d['student_pages']:
            o.append(f'<div class="ts-student"><h3>{ltr(E(sp["title"]))}</h3>' + blocks(sp['blocks'], img_base) + '</div>')
        if d.get('image_cards'):
            ic = d['image_cards']
            o.append(f'<div class="ts-cards"><h3>{ltr(E(ic["title"]))}</h3><p>{refs(ic["intro"])}</p>')
            for c in ic['cards']:
                o.append(f'<figure class="ts-card"><figcaption class="ts-card-h"><strong>{ltr(E(c["title"]))}</strong></figcaption>'
                         f'<img src="{E(img_base + c["src"])}" alt="{E(c["alt"])}" loading="lazy">'
                         f'<p>{refs(c["caption"])}</p><p class="ts-credit">{refs(c["credit"])}</p></figure>')
            o.append('</div>')
        o.append('<h3>' + tl('Support, challenge and access') + '</h3>' + table([tl('Need'), tl('What to offer')], d['support']))
        o.append('<h3>' + tl('How to assess it') + '</h3>' + (f'<p>{refs(d["rubric_intro"])}</p>' if d.get('rubric_intro') else '') + table(d['rubric']['head'], d['rubric']['rows'], 'ts-table ts-rubric'))
        o.append(TS_PRINT_CSS)
        o.append(f'<div class="ts-key"><h3>{E(answer_key_label(page, d))}</h3>' + blocks(d['answers_blocks'], img_base) + '</div>')
    else:
        o.append('<h3>Student tasks</h3>')
        o.append(f'<p class="ts-data-note">{refs(d["tasks_intro"])}</p>')
        dt = d['data_table']
        if 'row' in dt:
            o.append(table(dt['head'], [dt['row']], 'ts-table ts-data'))
        else:
            o.append(table(dt['head'], dt['rows'], 'ts-table ts-data'))
        if d.get('alert_table'):
            a_ = d['alert_table']; o.append(table(a_['head'], a_['rows'], 'ts-table ts-ref-table', a_.get('caption')))
        for h, qs in d['tasks']:
            o.append(f'<h4>{E(h)}</h4>' + ul(qs, 'ol', 'ts-questions'))
        o.append(TS_PRINT_CSS)
        o.append(f'<div class="ts-key"><h3>{E(answer_key_label(page, d))}</h3>')
        for h, p in d['answers']:
            o.append(f'<h4>{E(h)}</h4><p>{refs(p)}</p>')
        o.append('</div>')
        o.append('<h3>Support, challenge and access</h3>' + table(['Need', 'What to offer'], d['support']))
        o.append('<h3>How to assess it</h3>' + table(d['rubric']['head'], d['rubric']['rows'], 'ts-table ts-rubric'))
    o.append('<h3>' + tl('How this helps save planets') + '</h3><div class="ts-planet">'
             f'<p><strong>{tl("For people:")}</strong> {refs(d["planet"]["people"])}</p>'
             f'<p><strong>{tl("For nature:")}</strong> {refs(d["planet"]["nature"])}</p></div>')
    o.append('<h3>' + tl('How this lesson fits the standards') + '</h3>')
    o.append(table([tl('Standard'), tl('Official wording'), tl('How well it fits'), tl('What is and is not covered')], d['alignment'], 'ts-table ts-align'))
    if d.get('dimensions'):
        o.append('<h4>' + tl('The three dimensions of NGSS learning') + '</h4>' + table(d['dimensions']['head'], d['dimensions']['rows'], 'ts-table ts-dims'))
    o.append(f'<p class="ts-align-note">{refs(d["alignment_note"])}</p>')
    o.append(standards_html + '<!-- STD-SLOT -->')
    o.append('<h3 id="ts-sources">' + tl('Sources and further reading') + '</h3>')
    o.append('<p>' + tl('Each source was opened and checked on {0}. Source numbers match the superscript numbers on this sheet: select a number to jump here, and the arrow beside a source to return to the text. ').format(ltr(E(d["sources_checked"]))) + refs(d.get('endorse_note', 'This sheet was not reviewed or endorsed by NOAA, NASA, or the NGSS or Common Core organizations.')) + '</p><ol class="ts-sources">')
    for i, (t, c, u, lic) in enumerate(d['sources'], 1):
        tt = f'<bdi>{E(t)}</bdi>' if _LANG[0] in RTL else E(t)
        uu = f'<bdi dir="ltr"><a href="{E(u)}" target="_blank" rel="noopener">{E(u)}</a></bdi>' if _LANG[0] in RTL else f'<a href="{E(u)}" target="_blank" rel="noopener">{E(u)}</a>'
        if _LANG[0] in RTL:  # URL last, on its own line
            o.append(f'<li id="ts-src-{i}">{tl("&ldquo;")}{tt}{tl(",&rdquo;")} {ltr(E(c))}.' + (f' {ltr(E(lic))}.' if lic else '')
                     + (f' <a class="ts-back" href="#ts-r{i}-1" aria-label="{E(tl("Back to where source {0} is cited").format(i))}" title="{E(tl("Back to the text"))}">&#8593;</a>' if _SEEN.get(str(i)) else '')
                     + url_rtl(u) + '</li>')
            continue
        o.append(f'<li id="ts-src-{i}">{tl("&ldquo;")}{tt}{tl(",&rdquo;")} {ltr(E(c))}. {uu}.' + (f' {ltr(E(lic))}.' if lic else '')
                 + (f' <a class="ts-back" href="#ts-r{i}-1" aria-label="{E(tl("Back to where source {0} is cited").format(i))}" title="{E(tl("Back to the text"))}">&#8593;</a>' if _SEEN.get(str(i)) else '') + '</li>')
    o.append('</ol>')
    if x:
        o.append(f'<p class="ts-ext-line"><strong>{tl("Optional hands-on extension:")}</strong> {refs(x["line"])} ' + (url_rtl(x["url"]) if _LANG[0] in RTL else f'<bdi dir="ltr"><a href="{E(x["url"])}">{E(x["url"])}</a></bdi>') + '</p>')
    teach_start = len(o)
    if d.get('source_extra'):
        for t_ in d['source_extra']: o.append(f'<p>{refs(t_)}</p>')
    if d.get('design'):
        o.append(f'<h4>{tl("How this sheet is designed")}</h4><p>{ltr(E(d["design"]))}</p>')
    if d.get('credits'):
        o.append(f'<h4>{tl("License and credits")}</h4><p>{ltr(E(d["credits"]))}</p>')
    if d.get('site_links') and not d.get('teach_it_intro'):
        # Ocean sheets (Dec 6): short "On savingplanets.com" list.
        if _LANG[0] in RTL and base:
            o.append('<h4>' + ltr(tl('On savingplanets.com')) + '</h4>' + '<ul class="ts-site-links">' + ''.join(f'<li><a href="{E(base + u)}">{ltr(E(t))}</a>{url_rtl(base + u)}</li>' for t, u, *_ in d['site_links']) + '</ul>')
        else:
            o.append('<h4>' + ltr(tl('On savingplanets.com')) + '</h4>' + '<ul class="ts-site-links">' + ''.join(f'<li><a href="{E(base + u)}">{ltr(E(t))}{(" (" + ltr(E(base + u)) + ")") if base else ""}</a></li>' for t, u, *_ in d['site_links']) + '</ul>')
    elif d.get('site_links'):
        teach_start = len(o)
        # Approved-template "Teach it with savingplanets.com" section (Webb, Dec 6): blurbs; QR codes in the PDF only.
        o.append('<h3 id="ts-teach-it">Teach it with savingplanets.com</h3>')
        o.append(f'<p>{E(d["teach_it_intro"])}</p>')
        if pdf_mode:
            rows = []
            for ln in d['site_links']:
                t_, u_ = ln[0], ln[1]; blurb = ln[2] if len(ln) > 2 else ''; qr = ln[3] if len(ln) > 3 else ''
                cell = f'<strong>{E(t_)}</strong>' + (f'<br>{E(blurb)}' if blurb else '') + f'<br><a href="{E(base + u_)}">{E(base + u_)}</a>'
                q = f'<img class="ts-qr" src="{E(img_base + qr)}" alt="QR code for {E(base + u_)}">' if qr else ''
                rows.append(f'<tr><td>{cell}</td><td class="ts-qrcell">{q}</td></tr>')
            o.append('<div class="ts-table-wrap"><table class="ts-table ts-teachit"><thead><tr><th scope="col">Classroom link</th><th scope="col">Scan</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>')
        else:
            o.append('<ul class="ts-site-links">' + ''.join(
                f'<li><a href="{E(ln[0+1])}">{E(ln[0])}</a>' + (f' {E(ln[2])}' if len(ln) > 2 and ln[2] else '') + '</li>' for ln in d['site_links']) + '</ul>')
    teach_html = ''.join(o[teach_start:]) if d.get('teach_it_intro') and d.get('site_links') else ''
    if teach_html: del o[teach_start:]
    if d.get('further'):
        o.append(f'<p>{refs(d["further"])}</p>')
    o.append('<div class="ts-review" role="note"><h3>' + tl('Curriculum review' if curriculum_review(d) and not by_rule(d) else 'Review log') + '</h3>'
             + (f'<p>{review_text(d)}</p>' if review_text(d) else '')
             + table([tl('Step'), tl('Who'), tl('Date:').rstrip(':'), tl('Notes')], review_rows(d), 'ts-table ts-log')
             + ('<p>' + tl('Tried this in class? Tell us how it went, or what to fix, through the Teachers and Schools section of the Contact page. Corrections are credited.') + '</p>' if variant == 'tes' else '<p>Tried this in class? Tell us how it went, or what to fix, through the <a href="' + base + 'Contact.html#dept-teachers">Teachers and Schools section of the Contact page</a>' + (' (' + base + 'Contact.html#dept-teachers)' if base else '') + '. Corrections are credited.</p>') + '</div>')
    o.append(teach_html)
    _LANG[0] = 'en'; _LOCAL[0] = True
    return ''.join(o)

def standards_block(page):
    """Same output as build-standards.py block('en', page), so the two scripts agree."""
    D = json.load(open('assets/data/standards.json', encoding='utf8'))
    cs = D['pages'].get(page)
    if not cs: return None
    lis = ''.join(f'<li><a href="{D["codes"][c]["url"]}" target="_blank" rel="noopener"><strong>{E(c.replace("CCSS.ELA-LITERACY.", "CCSS "))}</strong></a> <span class="std-band">(Grade {D["codes"][c]["band"]})</span> <span lang="en">{E(D["codes"][c]["text"])}</span></li>' for c in cs)
    return ('<!-- STANDARDS:START --><div class="std-box"><h3>Standards Alignment</h3><p class="std-note">U.S. Next Generation Science Standards (NGSS) and Common Core. Official text, in English.</p>'
            f'<ul class="std-list">{lis}</ul></div><!-- STANDARDS:END -->')

def pdf_path(page):
    return 'assets/teacher-sheets/' + page.replace('.html', '') + '-teacher-sheet.pdf'

CSS_PREFIX = 'html body.pranjay.soln-page .teacher-box'
CSS_TPL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'teacher-sheet-v2.css.tpl')
def sheet_css():
    """The shared teacher sheet design, with the @P@ scope expanded (used in batchb.css and inlined into the teacher PDFs)."""
    return open(CSS_TPL, encoding='utf8').read().replace('@P@', CSS_PREFIX).strip() + '\n'
def sync_css(path='batchb.css'):
    """Write the shared design into batchb.css between TS-V2 markers (idempotent). Bump the ?v= cache strings separately."""
    css = open(path, encoding='utf8').read()
    block = '/* TS-V2:START */\n' + sheet_css() + '/* TS-V2:END */\n'
    if '/* TS-V2:START */' in css:
        new = re.sub(r'/\* TS-V2:START \*/.*?/\* TS-V2:END \*/\n', lambda m: block, css, count=1, flags=re.S)
    else:
        m = re.search(r'/\* 44px tap target for citation links.*?\n@media print \{\n  a\.ts-ref \{[^\n]*\}\n\}\n', css, re.S)
        if not m: raise SystemExit('batchb.css: citation block not found')
        new = css[:m.start()] + block + css[m.end():]
    if new != css:
        open(path, 'w', encoding='utf8').write(new); print('updated', path)
    else: print('unchanged', path)

# ---- SEO (Dec 6, 2026): LearningResource JSON-LD, PDF alternate link, Teachers hub index ----
SITE = 'https://www.savingplanets.com/'
CC_URL = 'https://creativecommons.org/licenses/by-sa/4.0/'
LR_RX = re.compile(r'<script type="application/ld\+json">((?:(?!</script>).)*?"@type": ?"LearningResource"(?:(?!</script>).)*?)</script>\n?', re.S)
def _plain(s):
    return re.sub(r'\s*\[\d+\]', '', str(s)).strip()
def iso_date(s):
    import datetime
    return datetime.datetime.strptime(s, '%B %d, %Y').date().isoformat()
def topic_name(src, d):
    m = re.search(r'<script type="application/ld\+json">(\{(?:(?!</script>).)*?"@type": ?"Article"(?:(?!</script>).)*?)</script>', src, re.S)
    if m:
        try: return json.loads(m.group(1)).get('headline') or d['title']
        except Exception: pass
    return d['title']
def learning_resource(page, d, src):
    D = json.load(open('assets/data/standards.json', encoding='utf8'))
    U = SITE + page
    al = []
    for std, text, level, note in d['alignment']:
        code = std.replace('NGSS ', '').replace('CCSS ', '')
        if std.startswith('NGSS'): fw, url = 'Next Generation Science Standards (NGSS)', f'https://www.nextgenscience.org/search-standards?keys={code}'
        elif code.startswith('MP.'): fw, url = 'Common Core State Standards (Mathematics)', 'https://www.thecorestandards.org/Math/Practice/'
        elif re.match(r'^\d\.[A-Z]+\.', code): fw, url = 'Common Core State Standards (Mathematics)', 'https://www.thecorestandards.org/Math/Content/' + code.replace('.', '/') + '/'
        else: fw, url = 'Common Core State Standards (ELA)', 'https://www.thecorestandards.org/ELA-Literacy/' + code.replace('.', '/') + '/'
        al.append({'@type': 'AlignmentObject', 'alignmentType': 'teaches', 'educationalFramework': fw, 'targetName': std, 'targetUrl': url,
                   'targetDescription': f'{level} fit. {_plain(text)}'})
    lr = {'@context': 'https://schema.org', '@type': 'LearningResource', '@id': U + '#teacher-sheet',
          'name': d['title'] + ': teacher sheet', 'description': _plain(d['lead']), 'url': U, 'mainEntityOfPage': U, 'inLanguage': 'en',
          'learningResourceType': 'lesson plan', 'educationalUse': 'instruction',
          'audience': {'@type': 'EducationalAudience', 'educationalRole': 'teacher'},
          'educationalLevel': 'Grades 6-8', 'typicalAgeRange': '11-14', 'timeRequired': 'PT60M', 'isAccessibleForFree': True,
          'license': d.get('license_url', CC_URL), 'teaches': [_plain(g) for g in d['goals']],
          'about': [{'@type': 'Thing', 'name': topic_name(src, d)}],
          'educationalAlignment': al,
          'datePublished': iso_date(d['sources_checked']), 'dateModified': iso_date(d['sources_checked']),
          'publisher': {'@id': SITE + '#organization'}, 'author': {'@id': SITE + '#organization'}}
    if os.path.exists(pdf_path(page)):
        lr['encoding'] = {'@type': 'MediaObject', 'name': d['title'] + ': teacher sheet (PDF)', 'contentUrl': SITE + pdf_path(page), 'encodingFormat': 'application/pdf'}
    lr['citation'] = [{'@type': 'CreativeWork', 'name': t, 'url': u} for t, c, u, *_ in d['sources'] if u.startswith('http')]
    return lr
def head_seo(src, page, d):
    """Insert or refresh the LearningResource JSON-LD and the PDF alternate link in <head> (idempotent)."""
    head, rest = src.split('</head>', 1)
    head = LR_RX.sub('', head)
    head = re.sub(r'<link rel="alternate" type="application/pdf"[^>]*>\n?', '', head)
    if not head.endswith('\n'): head += '\n'
    if os.path.exists(pdf_path(page)):
        head += f'<link rel="alternate" type="application/pdf" href="{pdf_path(page)}" title="{E(d["title"])}: teacher sheet (PDF)">\n'
    head += '<script type="application/ld+json">' + json.dumps(learning_resource(page, d, src), ensure_ascii=False) + '</script>\n'
    return head + '</head>' + rest

HUB_RX = re.compile(r'<!-- TS-INDEX:START -->.*?<!-- TS-INDEX:END -->', re.S)
HUB_LABELS = {
    'en': {'draft': 'Draft — review pending', 'legacy_in_review': 'Existing edition — curriculum review in progress', 'reviewed': 'Reviewed edition', 'candidate': 'Candidate under review', 'correction': 'Correction in progress',
           'h2': 'Full teacher sheets', 'intro': '{n} 60-minute lessons for grades 6 to 8, with numbered sources, an Answer Key and PDF. {d} draft lessons remain available for review, not as approved classroom editions. Check each review status before classroom use.'},
    'fr': {'draft': 'Brouillon — relecture en attente', 'legacy_in_review': 'Édition existante — relecture du programme en cours', 'reviewed': 'Édition relue', 'candidate': 'Candidat — relecture en cours', 'correction': 'Correction en cours',
           'h2': 'Fiches enseignants complètes', 'intro': '{n} leçons de 60 minutes pour le collège, avec sources numérotées, corrigé et PDF. {d} brouillons restent disponibles pour relecture, pas comme éditions de classe approuvées. Vérifiez le statut de chaque fiche avant de l’utiliser en classe.'},
    'es': {'draft': 'Borrador — revisión pendiente', 'legacy_in_review': 'Edición existente — revisión curricular en curso', 'reviewed': 'Edición revisada', 'candidate': 'Candidato — revisión en curso', 'correction': 'Corrección en curso',
           'h2': 'Fichas docentes completas', 'intro': '{n} lecciones de 60 minutos para secundaria, con fuentes numeradas, clave de respuestas y PDF. {d} borradores siguen disponibles para revisión, no como ediciones de aula aprobadas. Compruebe el estado de cada ficha antes de usarla en clase.'},
    'ar': {'draft': 'مسودة — المراجعة معلّقة', 'legacy_in_review': 'طبعة قائمة — مراجعة المنهج جارية', 'reviewed': 'طبعة مراجعة', 'candidate': 'مرشّح — المراجعة جارية', 'correction': 'التصحيح جارٍ',
           'h2': 'أوراق المعلمين الكاملة', 'intro': '{n} دروس مدتها 60 دقيقة للصفوف 6 إلى 8، مع مصادر مرقّمة ومفتاح إجابات وملف PDF. تبقى {d} مسودات متاحة للمراجعة، لا كطبعات صفية معتمدة. تحقق من حالة كل ورقة قبل استخدامها في الصف.'},
    'it': {'draft': 'Bozza — revisione in sospeso', 'legacy_in_review': 'Edizione esistente — revisione curricolare in corso', 'reviewed': 'Edizione revisionata', 'candidate': 'Candidato — revisione in corso', 'correction': 'Correzione in corso',
           'h2': 'Schede complete per l’insegnante', 'intro': '{n} lezioni di 60 minuti per la scuola secondaria di primo grado, con fonti numerate, soluzioni e PDF. {d} bozze restano disponibili per la revisione, non come edizioni di classe approvate. Controllare lo stato di ogni scheda prima dell’uso in classe.'},
    'he': {'draft': 'טיוטה — הבדיקה ממתינה', 'legacy_in_review': 'מהדורה קיימת — בדיקת תוכנית הלימודים בעיצומה', 'reviewed': 'מהדורה שנבדקה', 'candidate': 'מועמד — הבדיקה בעיצומה', 'correction': 'התיקון בעיצומו',
           'h2': 'דפי מורה מלאים', 'intro': '{n} שיעורים בני 60 דקות לכיתות ו–ח, עם מקורות ממוספרים, מפתח תשובות וקובץ PDF. {d} טיוטות נשארות זמינות לבדיקה, לא כמהדורות כיתה מאושרות. בדקו את מצב כל דף לפני השימוש בכיתה.'},
}
MATERIAL_TYPES = {'calculation', 'currency'}

def open_material_sheets():
    path = 'data/teacher-sheets/corrections-ledger.json'
    if not os.path.exists(path):
        return set()
    ledger = json.load(open(path, encoding='utf8'))
    return {e['sheet'] for e in ledger.get('entries', [])
            if e.get('status') == 'open' and e.get('type') in MATERIAL_TYPES}

def hub_block(lang='en'):
    labels = HUB_LABELS[lang]
    correcting = open_material_sheets()
    items = []
    prefix = '' if lang == 'en' else '../'
    for f in sorted(glob.glob('data/teacher-sheets/en/*.json')):
        d = json.load(open(f, encoding='utf8')); pg = d['page']
        sheet = pg.replace('.html', '')
        local_page = pg if lang == 'en' else (f'{lang}/{pg}' if os.path.exists(f'{lang}/{pg}') else None)
        if lang == 'en':
            if not os.path.exists(pg): continue
        elif local_page is None:
            continue
        pdf = pdf_path(pg)
        if not os.path.exists(pdf): continue  # only actual full-PDF editions in this collection
        state = 'candidate' if d.get('candidate_status') else pdf_release_state(pdf)
        if sheet in correcting and state == 'reviewed':
            state = 'correction'
        href_page = pg if lang == 'en' else pg
        href_pdf = pdf if lang == 'en' else prefix + pdf
        title = d['title']
        items.append((title, href_page, href_pdf, state))
    items.sort(key=lambda x: x[0].lower())
    # English titles stay left-to-right on the Arabic and Hebrew hubs. Without
    # isolation, a trailing question mark takes the page direction and appears
    # on the left of the English title.
    def title_html(title):
        escaped = E(title)
        if lang in RTL:
            return f'<bdi dir="ltr">{escaped}</bdi>'
        return escaped
    lis = ''.join(f'<li><a href="{E(pg)}#teachers">{title_html(t)}</a> <span class="ts-hub-pdf">(<a href="{E(pdf)}">PDF</a>)</span> <span class="ts-hub-status">{E(labels[state])}</span></li>' for t, pg, pdf, state in items)
    drafts = sum(state == 'draft' for _, _, _, state in items)
    direction = ' dir="rtl"' if lang in ('ar', 'he') else ''
    return ('<!-- TS-INDEX:START --><section class="sp-hub ts-hub" id="teacher-sheets" aria-labelledby="ts-hub-h"' + direction + '><style>.ts-hub{max-width:62rem;margin:1.5rem auto;padding:0 1rem}.ts-hub ul{columns:2 22rem;column-gap:2rem;padding-inline-start:1.2rem;margin:.6rem 0}.ts-hub li{break-inside:avoid;margin:.25rem 0;line-height:1.4}.ts-hub a{display:inline-block;padding:.2rem 0;min-height:44px;box-sizing:border-box}.ts-hub .ts-hub-pdf{white-space:nowrap}</style>'
            f'<h2 id="ts-hub-h">{labels["h2"]}</h2><p>{labels["intro"].format(n=len(items), d=drafts)}</p>'
            f'<ul>{lis}</ul></section><!-- TS-INDEX:END -->')
def update_hub(path='Teachers.html', lang='en'):
    s = open(path, encoding='utf8').read()
    blk = hub_block(lang)
    if HUB_RX.search(s): new = HUB_RX.sub(lambda m: blk, s, count=1)
    else: new = s.replace('<!-- TEACHHOME:END -->', '<!-- TEACHHOME:END -->' + blk, 1)
    if new != s: open(path, 'w', encoding='utf8').write(new); print('updated', path)
    else: print('unchanged', path)
def update_hubs():
    update_hub('Teachers.html', 'en')
    for lang in ('fr', 'es', 'ar', 'it', 'he'):
        update_hub(f'{lang}/Teachers.html', lang)

EARLY = ('<script>/*sheet-early*/(function(){var d=document,e=d.documentElement;'
         'if(!(/[?&]sheet=1\\b/.test(location.search)||/^#sheet\\b/.test(location.hash)))return;'
         "e.classList.add('sheet-view');function b(){if(d.body){d.body.classList.add('sheet-view');return 1}}"
         'if(!b()){new MutationObserver(function(m,o){if(b())o.disconnect()}).observe(e,{childList:true})}'
         "var s=d.createElement('style');s.textContent='html.sheet-view:not(.sheet-ready) body{visibility:hidden}';d.head.appendChild(s);"
         "var t0=Date.now();function r(){requestAnimationFrame(function(){e.classList.add('sheet-ready')})}"
         "function ok(){var l=d.querySelectorAll('link[rel=preload][as=style],link[rel=stylesheet]');for(var i=0;i<l.length;i++){if(l[i].rel=='preload'||!l[i].sheet)return 0}return 1}"
         "function t(){if(ok()||Date.now()-t0>3500)r();else setTimeout(t,40)}"
         "d.addEventListener('DOMContentLoaded',t);setTimeout(r,5000)})();</script>")
def early_class(src):
    # Dec 6, 2026: put the sheet-view class on <html> and <body> before first paint, so ?sheet=1 does not reflow when batchb.js (deferred) runs.
    if '/*sheet-early*/' in src: return re.sub(r'<script>/\*sheet-early\*/.*?</script>', lambda m: EARLY, src, count=1, flags=re.S)
    return src.replace('</head>', EARLY + '</head>', 1)

def apply(page):
    d = json.load(open(f'data/teacher-sheets/en/{page.replace(".html", "")}.json', encoding='utf8'))
    src = open(page, encoding='utf8').read()
    m = re.search(r'(<!-- TEACHER:START -->)(.*?)(<!-- TEACHER:END -->)', src, re.S)
    if not m: raise SystemExit(f'{page}: no TEACHER block')
    block = m.group(2)
    sec = re.match(r'\s*(<section[^>]*>)', block).group(1)
    if 'ts-v2' not in sec: sec = sec.replace('class="', 'class="ts-v2 ', 1)
    h2 = re.search(r'<h2[^>]*>.*?</h2>\s*(<p class="sol-top">.*?</p>)?', block, re.S).group(0)
    act = re.search(r'<p class="teacher-actions">.*?</p>', block, re.S)
    actions = act.group(0) if act else '<p class="teacher-actions"><a href="Teachers.html">All teacher sheets</a></p>'
    std = re.search(r'<!-- STANDARDS:START -->.*?<!-- STANDARDS:END -->', block, re.S)
    std = std.group(0) if std else ''
    std = standards_block(page) or std
    pdf = pdf_path(page)
    new = sec + '\n' + render(d, h2, actions, std, pdf if os.path.exists(pdf) else None, page=page) + '</section>'
    out = src[:m.start(2)] + new + src[m.end(2):]
    out = head_seo(out, page, d)
    out = early_class(out)
    if out != src:
        open(page, 'w', encoding='utf8').write(out); print('updated', page)
    else: print('unchanged', page)

if __name__ == '__main__':
    sync_css()
    pages = sys.argv[1:] or [os.path.basename(p).replace('.json', '.html') for p in sorted(glob.glob('data/teacher-sheets/en/*.json'))]
    for p in pages: apply(p)
    update_hubs()
