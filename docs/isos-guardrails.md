# NTYDO — Guardrails NIST / ISO

Fecha: 2026-12-12. Guía de controles, no certificación ISO.

- NIST: smoke --json y nist-release-check.sh (sin --json) antes de push.
- ISO/IEC 27001 (guía): secretos fuera del repo, acceso mínimo,
  revisión HITL antes de publicar, registro de cambios.
- ISO/IEC 42001 (guía): HITL en IA, plan antes de ejecutar,
  registro de skill/tier, healthcheck por prioridad.
- MoE: Tier 0 <4096, Tier 1 >=4096, Tier 2 HITL, Tier 3 cloud solo
  con --allow-cloud. Claves por entorno/página segura, nunca en repo.
- Super-admin: repo privado, solo Tailscale Zero Trust, sin puertos públicos.
- Auth: OIDC/OAuth2 estándar, MFA, roles free/pro/super-admin.
- Kyber/ML-KEM (FIPS 203): solo librería auditada, híbrido, rotación de claves.
- Licencia: ver LICENSE. Copyright 2026 Emmanuel Díaz Ortega.
