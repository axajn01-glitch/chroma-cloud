# CHROMA CLOUD — agent guidance

Keep this standalone browser utility local-first: image/GLB input is processed in the browser, without an upload or required backend. Preserve supported formats and existing workflows unless the requested change explicitly alters them. Do not describe image-derived relief or thickness as genuine 3D reconstruction, or a configured resource limit as tested performance.

Read the relevant source and documentation for the task:
- `index.html` for app behavior and interface.
- `docs/formats-and-limits.md` for format, algorithm and resource-limit changes.
- `docs/touchdesigner.md` for TouchDesigner interoperability.
- `tests/README.md` and `.github/workflows/check.yml` for validation.

Make reversible changes autonomously; use a reviewable branch for substantial changes. Keep documentation consistent with changed behavior. Avoid adding dependencies, backend services, or network processing without a concrete need and authorization. Licensing, publication settings, destructive changes and paid services require owner approval.

Verify changes proportionately. For format/algorithm changes, run the affected Python checks and validate representative actual browser exports (point count, finite coordinates, RGB, encoding); for UI changes, inspect the working page and affected interactions. Use the existing CI checks where relevant. Report the exact test scope, version, results and untested conditions. A passing parser fixture or JS syntax check is not proof of runtime browser performance or TouchDesigner compatibility. Claim the latter only with actual import/render evidence for the relevant TD version, format and point count; otherwise document the limitation.

Do not alter unrelated assets or history. Do not add private source images, research records, user data, credentials or other unpublished project material to this public repository.
