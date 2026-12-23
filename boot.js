/* Amber Fugedi — pre-render state. Loaded synchronously in <head> on the
   two course pages ONLY, and deliberately not deferred.

   This decides whether the buy button and the price are shown before the
   page paints. Deferred, or folded into main.js, a reader would see the
   shipped state flash and then change, which on a page selling a course
   is the worst possible thing to be uncertain about.

   It was an inline <script> until 2026-12-23. Inline is exactly what a
   Content-Security-Policy with script-src 'self' forbids, and hashing it
   instead would have left a trap: this site has no build step, so the
   day someone edited the script and not the hash it would stop running
   and the flash would come back silently. A same-origin file cannot
   drift that way. Byte-identical to the block it replaces. */
(function () {
try {
      var el = document.documentElement;
      var dflt = el.getAttribute("data-sale");          /* the shipped state */
      var q = new URLSearchParams(location.search);
      if (q.has("buy")) {
        var v = q.get("buy");
        sessionStorage.setItem("af-buy", v === "0" ? "0" : v === "test" ? "test" : "1");
      }
      var f = sessionStorage.getItem("af-buy");
      /* Symmetric on purpose: the flag can force EITHER state, so at
         launch the only edit is data-sale="wait" -> "open" on this tag
         and ?buy=0 still previews the waitlist. */
      el.setAttribute("data-sale", f === "0" ? "wait" : f ? "open" : dflt);
      if (f === "test") el.setAttribute("data-pay", "test");
    } catch (e) {}
})();
