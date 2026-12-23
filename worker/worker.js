const DISHES = {
  "1": { dish: "עוגת גזר", nuts: true, answer: "כן – יש בה אגוזי מלך" },
  "2": { dish: "סלט ירקות", nuts: false, answer: "לא – אין בה אגוזים" },
  "3": { dish: "קערת קוואקר עם שקדים", nuts: true, answer: "כן – יש בה שקדים" }
};

export default {
  async fetch(request) {
    const url = new URL(request.url);
    const id = url.searchParams.get("dish");
    const headers = {
      "Content-Type": "application/json; charset=utf-8",
      "Access-Control-Allow-Origin": "*"
    };
    const item = DISHES[id];
    if (!item) {
      return new Response(JSON.stringify({ error: "מנה לא מוכרת. נסי ?dish=1, ?dish=2 או ?dish=3" }), { status: 404, headers });
    }
    return new Response(JSON.stringify(item), { headers });
  }
};
