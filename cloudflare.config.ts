// cf deploy public — les deux domaines sont gérés dans Cloudflare.
export default {
  worker: {
    name: "racines",
    compatibilityDate: "2026-06-01",
    workersDev: false,
    previewUrls: false,
    assets: { notFoundHandling: "404-page" },
  },
};
