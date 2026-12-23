# שיעור 9 – Full Stack (שירה דביר)

## קישורים לפרויקט
* **חדר האוכל (Frontend – Cloudflare Pages):** https://agent-card-shira.pages.dev
* **המטבח (Backend – Cloudflare Worker):** https://chef-kitchen-shira.shiradvir.workers.dev
* **בדיקת מנה 1 (עוגת גזר):** https://chef-kitchen-shira.shiradvir.workers.dev/?dish=1
* **בדיקת מנה 2 (סלט ירקות):** https://chef-kitchen-shira.shiradvir.workers.dev/?dish=2
* **תרשים זרימת נתונים:** ראו קובץ `diagram.md`

## מה נבנה
* **B0:** הכנת סביבת העבודה ומאגר GitHub.
* **B1:** העלאת אתר סטטי (Frontend) ל-Cloudflare Pages.
* **B2:** הקמת Worker (Backend) ב-Cloudflare Workers שמחזיר JSON עם CORS.
* **B3:** חיבור הכפתורים באתר לשף בענן והוספת `diagram.md`.
* **B4:** הקמת שרת מקומי (`local/hello.html`) ומנהרת Cloudflare Tunnel (`cloudflared`) שנבדקה מהטלפון.
* **B5:** תיעוד, שמירת צילומי מסך והעלאה ל-GitHub.

## צילומי מסך
### B1 – כרטיס הביקור הראשוני (Cloudflare Pages)
![B1 Frontend Card](screens/b1-frontend-card.png)

### B2 – תשובת השף בפורמט JSON (Cloudflare Worker)
![B2 Worker JSON](screens/b2-worker-json.png)

### B3 – האתר מחובר לשף בענן
![B3 Frontend Connected](screens/b3-frontend-connected.png)

### B4 – המסדרון הפרטי מהטלפון (Cloudflare Tunnel)
![B4 Tunnel Phone](screens/b4-tunnel-phone.jpeg)


### B4 – הדף לאחר סגירת המנהרה (Error / לא זמין)
![B4 Tunnel Closed](screens/b4-tunnel-closed.jpeg)

## הסברים, ניתוחים ותובנות
* **הפרדה בין Frontend ל-Backend:** האתר (Cloudflare Pages) אחראי רק על התצוגה וחוויית המשתמש ("חדר האוכל"), בעוד ה-Worker ("המטבח") מנהל את הלוגיקה ומחזיר נתונים גולמיים בפורמט JSON. הפרדה כזו מאפשרת לעדכן עיצוב או לוגיקה בנפרד ומקלה על תחזוקה.
* **חשיבות ה-CORS:** ללא כותרות `Access-Control-Allow-Origin`, הדפדפן חוסם את הבקשה מהאתר (`pages.dev`) לשרת (`workers.dev`) מטעמי אבטחה. הגדרת CORS ב-Worker פתרה זאת ואפשרה תקשורת תקינה.
* **Cloudflare Tunnel לעומת שרת בענן:** המנהרה מאפשרת לחשוף שירות מקומי מהמחשב האישי לעולם באופן זמני ומאובטח בלי לפתוח פורטים בראוטר, אך היא תלויה בכך שהמחשב והתהליך דלוקים. ברגע שסוגרים את חלונות השרת והמנהרה — הגישה נפסקת מיד.
* **למידה ופתרון תקלות:** במהלך העבודה נפתרו בעיות מעשיות כמו שגיאת סביבה (הרצת שרת מקומי עם `npx serve` כש-`python` לא מוגדר ב-PATH), סוגריים מרובעים שגרמו לחיפוש בגוגל במקום פתיחה ישירה ב-Safari, והתאמת סיומת קובץ תמונה (`.jpeg`) ב-`README.md`.


### B1 – האתר פתוח בטלפון (Cloudflare Pages)
![B1 Frontend Phone](screens/b1-frontend-phone.jpeg)
