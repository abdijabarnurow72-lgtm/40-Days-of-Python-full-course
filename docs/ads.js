/* AdSense site verification for public learning pages only.
 * Ads are served only after Google approves the site and Auto ads are enabled
 * in the publisher's AdSense account. Never include on auth or private lesson pages.
 */
(() => {
  const PUBLISHER_ID = "ca-pub-5711327276371484";
  const script = document.createElement("script");
  script.async = true;
  script.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + encodeURIComponent(PUBLISHER_ID);
  script.crossOrigin = "anonymous";
  document.head.appendChild(script);
})();
