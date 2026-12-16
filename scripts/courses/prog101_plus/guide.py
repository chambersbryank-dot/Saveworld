"""ENGR 130 Solving Guide card (Dec 15 2026). PDFs built by scripts/tplus-solving-guide.py prog101 and put on R2 by
.github/workflows/course-guide.yml (scripts/guide-r2.py), which writes guide_urls.json next to this file; the card appears
once that file exists."""
import json
import os

from .common import L

_U = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guide_urls.json')
GUIDE = {
 'title': L('Saving Planets ENGR 130 Intro to Programming Solving Guide ¦ Guide de résolution Saving Planets, ENGR 130 Initiation à la programmation ¦ Guía de resolución Saving Planets de ENGR 130 Introducción a la programación ¦ دليل الحل من Saving Planets لمقرر ENGR 130 مدخل إلى البرمجة ¦ Guida alla risoluzione Saving Planets di ENGR 130 Programmazione di base ¦ מדריך הפתרון של Saving Planets ל־ENGR 130 מבוא לתכנות'),
 'card': L('(PDF, {pages} pages). Every unit’s solving roadmap, “Python you need”, worked examples with code and output, Try it checkpoint, practice set and common misconceptions in one printable file, each unit tied to its free Python reading, with an answer key at the end. ¦ '
           '(PDF, {pages} pages). La feuille de route, « Le Python qu’il vous faut », les exemples résolus avec code et sortie, l’exercice « À vous », la série d’exercices et les erreurs courantes de chaque unité dans un seul fichier imprimable, chaque unité reliée à sa lecture Python gratuite, avec un corrigé à la fin. ¦ '
           '(PDF, {pages} páginas). La hoja de ruta, «El Python que necesitas», los ejemplos resueltos con código y salida, el «Inténtalo», la serie de práctica y los errores comunes de cada unidad en un solo archivo imprimible, cada unidad vinculada a su lectura gratuita de Python, con solucionario al final. ¦ '
           '(PDF، {pages} صفحة). خريطة طريق الحل و«بايثون الذي تحتاجه» والأمثلة المحلولة بشيفرتها وناتجها و«جرّب بنفسك» ومجموعة التمارين والأخطاء الشائعة لكل وحدة في ملف واحد قابل للطباعة، وكل وحدة مرتبطة بقراءتها المجانية في بايثون، مع مفتاح للإجابات في النهاية. ¦ '
           '(PDF, {pages} pagine). Il percorso di risoluzione, «Il Python che ti serve», gli esempi svolti con codice e output, il «Prova tu», la serie di esercizi e gli errori comuni di ogni unità in un unico file stampabile, ogni unità collegata alla sua lettura Python gratuita, con le soluzioni alla fine. ¦ '
           '(PDF, {pages} עמודים). מפת הדרכים לפתרון, „ה-Python שתצטרכו”, דוגמאות פתורות עם קוד ופלט, „נסו בעצמכם”, סדרת תרגול וטעויות נפוצות של כל יחידה בקובץ אחד להדפסה, כל יחידה קשורה לקריאת ה-Python החינמית שלה, עם מפתח תשובות בסוף.'),
 'urls': {k: tuple(v) for k, v in json.load(open(_U, encoding='utf8')).items()} if os.path.exists(_U) else {},
}
