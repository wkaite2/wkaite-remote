const config = window.WKAITE_RELEASE;
for (const link of document.querySelectorAll("[data-asset]")) {
  const asset = config.assets[link.dataset.asset];
  if (asset) {
    // Always resolve against this page, so downloads go directly to
    // http://220.154.11.66:21120/ and never through GitHub.
    const url = new URL(asset, document.baseURI);
    link.href = url.href;
    link.setAttribute("download", asset);
  }
}
