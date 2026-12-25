# Market Robótic 2.1

## Decisiones
- HTML/CSS/JS nativos, sin backend ni dependencias.
- Catálogo Static vacío hasta productos reales autorizados.
- Sin formularios ni datos personales hasta canal, titular legal y RGPD aprobados.

## Modificaciones
- JS robusto: errores HTTP/JSON, referencias DOM explícitas, render seguro, estados vacíos.
- Accesibilidad: skip link, foco visible, aria-live, etiquetas y responsive.
- SEO por página: canonical y Open Graph.
- Validación ampliada y workflow GitHub Actions.

## Pruebas
- PASS tests/validate.py (JSON, estructura, catálogo vacío, enlaces, SEO, secretos).
- REVIEW accesibilidad manual WCAG 2.2 AA y Lighthouse en producción tras merge.
- REVIEW datos comerciales/legales pendientes.

## Pendiente humano
Canal de contacto, titular legal, RGPD, condiciones, precios y productos Static autorizados.
