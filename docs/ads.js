/* AdSense preparation for public learning pages only.
 * Keep disabled until Google approves the site and you add your own publisher ID.
 * Never add this script to auth.html or lessons.html.
 */
(() => {
  const PUBLISHER_ID = ""; // Example format: ca-pub-1234567890123456
  const ENABLE_AUTO_ADS = false;

  if (!ENABLE_AUTO_ADS || !PUBLISHER_ID.startsWith("ca-pub-") || PUBLISHER_ID.length !== 23 || !/^[0-9]{16}$/.test(PUBLISHER_ID.slice(7))) return;

  const script = document.createElement("script");
  script.async = true;
  script.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + encodeURIComponent(PUBLISHER_ID);
  script.crossOrigin = "anonymous";
  document.head.appendChild(script);
})();
